"""
统一 LLM 客户端模块

支持多模型提供商，自动降级策略：
1. Claude 3.5 Sonnet (优先)
2. qwen3.8-max (default OpenAI-compatible generation model)

环境变量配置：
- ANTHROPIC_API_KEY: Claude API 密钥 (可选，优先使用)
- OPENAI_API_KEY: OpenAI API 密钥 (必需，用于降级和 Embedding)
- OPENAI_BASE_URL: OpenAI 兼容接口地址 (可选，用于代理或百炼等兼容服务)
- CLAUDE_MODEL: Claude 模型名称 (默认 claude-sonnet-4-20250514)
- OPENAI_MODEL: OpenAI-compatible generation model name (default qwen3.8-max)
- LLM_ENABLE_FALLBACK: 是否启用降级 (默认 true)
- LLM_TIMEOUT: LLM 请求超时时间，单位秒 (默认 30)
"""

import os
import logging
import time
from typing import Optional, Tuple
from dataclasses import dataclass
from enum import Enum

try:
    from .env import get_bool, load_project_env
except ImportError:
    from env import get_bool, load_project_env

logger = logging.getLogger(__name__)


def _model_requires_stream(model_name: str) -> bool:
    """Return True for models whose stable SSBR path uses streaming chat."""
    normalized = model_name.lower()
    return normalized.startswith("glm-4.5") or normalized.startswith("qwen3.8-max")


def _model_requires_thinking(model_name: str) -> bool:
    """Return True when the provider requires thinking mode for this model."""
    normalized = model_name.lower()
    return normalized == "deepseek-v4-flash-0731" or normalized.startswith(
        "qwen3.8-max"
    )


def _load_dotenv():
    """从项目根目录加载简单的 KEY=VALUE .env 配置。"""
    try:
        current = os.path.abspath(__file__)
        parent = os.path.dirname(current)
        while parent and parent != os.path.dirname(parent):
            env_file = os.path.join(parent, ".env")
            if os.path.exists(env_file):
                with open(env_file, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if not line or line.startswith("#") or "=" not in line:
                            continue
                        key, value = line.split("=", 1)
                        key = key.strip()
                        value = value.strip().strip('"').strip("'")
                        if key and value and key not in os.environ:
                            os.environ[key] = value
                return
            parent = os.path.dirname(parent)
    except Exception:
        pass


load_project_env()


class LLMProvider(Enum):
    """LLM 提供商"""
    CLAUDE = "claude"
    OPENAI = "openai"


@dataclass
class LLMConfig:
    """LLM 配置"""
    # Claude 配置
    claude_model: str = "claude-sonnet-4-20250514"
    claude_api_key: Optional[str] = None
    
    # OpenAI 配置 (降级)
    openai_model: str = "qwen3.8-max"
    openai_api_key: Optional[str] = None
    openai_base_url: Optional[str] = None
    openai_stream: bool = False
    openai_fallback_models: Tuple[str, ...] = ()
    disable_thinking: bool = False
    thinking_budget: Optional[int] = 4096
    
    # 通用配置
    max_tokens: int = 800
    temperature: float = 0.0
    top_p: float = 1.0
    timeout: float = 30.0
    transport_max_retries: int = 2
    
    # 降级策略
    enable_fallback: bool = True  # 是否启用降级
    max_attempts: int = 2
    retry_backoff_seconds: float = 1.0
    seed: Optional[int] = None
    
    @classmethod
    def from_env(cls) -> "LLMConfig":
        """从环境变量加载配置"""
        openai_model = os.environ.get("OPENAI_MODEL", "qwen3.8-max")
        openai_base_url = os.environ.get("OPENAI_BASE_URL")
        fallback_models = tuple(
            model.strip()
            for model in os.environ.get("LLM_FALLBACK_MODELS", "").split(",")
            if model.strip() and model.strip() != openai_model
        )
        default_stream = _model_requires_stream(openai_model)
        return cls(
            claude_api_key=os.environ.get("ANTHROPIC_API_KEY"),
            openai_api_key=os.environ.get("OPENAI_API_KEY"),
            openai_base_url=openai_base_url,
            claude_model=os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-20250514"),
            openai_model=openai_model,
            openai_stream=get_bool("LLM_STREAM", default_stream),
            openai_fallback_models=fallback_models,
            disable_thinking=get_bool(
                "LLM_DISABLE_THINKING",
                bool(openai_base_url and "dashscope" in openai_base_url.lower())
                and not _model_requires_thinking(openai_model),
            ),
            thinking_budget=(
                max(1, int(os.environ.get("LLM_THINKING_BUDGET", "4096")))
                if _model_requires_thinking(openai_model)
                else None
            ),
            max_tokens=int(os.environ.get("QA_MAX_TOKENS", "800")),
            temperature=float(os.environ.get("QA_TEMPERATURE", "0")),
            top_p=float(os.environ.get("QA_TOP_P", "1")),
            timeout=float(os.environ.get("LLM_TIMEOUT", "30")),
            transport_max_retries=max(
                0, int(os.environ.get("LLM_TRANSPORT_MAX_RETRIES", "2"))
            ),
            enable_fallback=get_bool("LLM_ENABLE_FALLBACK", True),
            max_attempts=max(1, int(os.environ.get("LLM_MAX_ATTEMPTS", "2"))),
            retry_backoff_seconds=max(0.0, float(os.environ.get("LLM_RETRY_BACKOFF_SECONDS", "1"))),
            seed=int(os.environ["LLM_SEED"]) if os.environ.get("LLM_SEED") else None,
        )


class UnifiedLLMClient:
    """
    统一 LLM 客户端
    
    使用策略:
    1. 如果配置了 ANTHROPIC_API_KEY → 尝试 Claude
    2. Claude 失败 + enable_fallback → 降级到 OpenAI
    3. 没有 Claude Key → 直接使用 OpenAI
    
    Usage:
        client = UnifiedLLMClient()
        response, provider = client.chat(
            system_prompt="你是专家...",
            user_prompt="用户问题..."
        )
        print(f"使用 {provider.value} 生成回答")
    """
    
    def __init__(self, config: Optional[LLMConfig] = None):
        """
        初始化统一 LLM 客户端
        
        Args:
            config: LLM 配置，默认从环境变量加载
        """
        self.config = config or LLMConfig.from_env()
        self._claude_client = None
        self._openai_client = None
        self._last_provider: Optional[LLMProvider] = None
        self._fallback_used: bool = False
        self._fallback_reason: Optional[str] = None
        self._last_attempt_count: int = 0
        self._last_model_name: Optional[str] = None
    
    def _get_claude_client(self):
        """获取 Claude 客户端（延迟初始化）"""
        if self._claude_client is None and self.config.claude_api_key:
            try:
                from anthropic import Anthropic
                self._claude_client = Anthropic(
                    api_key=self.config.claude_api_key,
                    timeout=self.config.timeout
                )
                logger.debug("Claude 客户端初始化成功")
            except ImportError:
                logger.warning("anthropic 包未安装，无法使用 Claude。安装: pip install anthropic>=0.18.0")
                return None
            except Exception as e:
                logger.warning(f"Claude 客户端初始化失败: {e}")
                return None
        return self._claude_client
    
    def _get_openai_client(self):
        """获取 OpenAI 客户端（延迟初始化）"""
        if self._openai_client is None:
            if not self.config.openai_api_key:
                raise RuntimeError("OpenAI 客户端不可用，请设置 OPENAI_API_KEY 环境变量")
            try:
                from openai import OpenAI
                client_kwargs = {
                    "api_key": self.config.openai_api_key,
                    "timeout": self.config.timeout,
                    "max_retries": self.config.transport_max_retries,
                }
                if self.config.openai_base_url:
                    client_kwargs["base_url"] = self.config.openai_base_url
                self._openai_client = OpenAI(**client_kwargs)
                logger.debug("OpenAI 客户端初始化成功")
            except ImportError as exc:
                raise ImportError("openai 包未安装。安装: pip install openai>=1.0.0") from exc
        return self._openai_client
    
    def chat(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> Tuple[str, LLMProvider]:
        """
        发送聊天请求，自动处理降级
        
        Args:
            system_prompt: 系统提示词
            user_prompt: 用户提示词
        
        Returns:
            tuple[回答文本, 使用的提供商]
        
        Raises:
            RuntimeError: 所有提供商都不可用时抛出
        """
        # 重置降级状态
        self._fallback_used = False
        self._fallback_reason = None
        
        # 策略1: 尝试 Claude (如果配置了)
        if self.config.claude_api_key:
            try:
                response = self._call_with_retry(
                    self._call_claude, system_prompt, user_prompt, "Claude"
                )
                self._last_provider = LLMProvider.CLAUDE
                logger.info(f"Using Claude ({self.config.claude_model}) for answer generation")
                return response, LLMProvider.CLAUDE
            except Exception as e:
                error_msg = str(e)[:200]
                logger.warning(f"Claude call failed: {error_msg}")
                
                if not self.config.enable_fallback:
                    raise RuntimeError(f"Claude call failed and fallback is disabled: {error_msg}") from e
                
                # 记录降级原因（后台日志，用户不可见）
                self._fallback_used = True
                self._fallback_reason = error_msg
                logger.info(f"Fallback triggered: Claude -> OpenAI-compatible provider (reason: {error_msg})")
        
        # 策略2: 使用 OpenAI (降级或默认)
        errors = []
        for model_name in self._openai_model_candidates():
            try:
                response = self._call_with_retry(
                    lambda system, user: self._call_openai(
                        system, user, model_name=model_name
                    ),
                    system_prompt,
                    user_prompt,
                    f"Alibaba Cloud Bailian/DashScope model {model_name}",
                )
                self._last_provider = LLMProvider.OPENAI
                self._last_model_name = model_name
                if model_name != self.config.openai_model:
                    self._fallback_used = True
                    self._fallback_reason = errors[-1] if errors else "primary model unavailable"
                    logger.info("Model fallback succeeded; using %s", model_name)
                else:
                    logger.info("Using Alibaba Cloud Bailian/DashScope model %s", model_name)
                return response, LLMProvider.OPENAI
            except Exception as exc:
                error_msg = str(exc)[:300]
                errors.append(f"{model_name}: {error_msg}")
                logger.warning("Model %s failed: %s", model_name, error_msg)

        final_error = "; ".join(errors)[-800:] or "no model configured"
        logger.error("All OpenAI-compatible models failed: %s", final_error)
        raise RuntimeError(f"All LLM providers are unavailable: {final_error}")

    def _openai_model_candidates(self) -> Tuple[str, ...]:
        """Return the de-duplicated primary and fallback model list."""
        return tuple(dict.fromkeys((self.config.openai_model, *self.config.openai_fallback_models)))

    def _call_with_retry(self, call, system_prompt: str, user_prompt: str, label: str) -> str:
        """Retry transport errors and invalid empty/truncated responses."""
        last_error: Optional[Exception] = None
        for attempt in range(1, self.config.max_attempts + 1):
            self._last_attempt_count = attempt
            try:
                response = call(system_prompt, user_prompt)
                if not self._is_valid_response(response):
                    raise RuntimeError(f"{label} returned an empty or invalid answer")
                return response.strip()
            except Exception as exc:
                last_error = exc
                if attempt >= self.config.max_attempts:
                    break
                delay = self.config.retry_backoff_seconds * (2 ** (attempt - 1))
                logger.warning(
                    "%s attempt %d/%d failed: %s; retrying in %.1fs",
                    label,
                    attempt,
                    self.config.max_attempts,
                    str(exc)[:200],
                    delay,
                )
                if delay:
                    time.sleep(delay)
        raise RuntimeError(
            f"{label} failed after {self.config.max_attempts} attempts: {last_error}"
        )

    def _is_valid_response(self, response: Optional[str]) -> bool:
        minimum_length = max(1, int(os.environ.get("LLM_MIN_RESPONSE_CHARS", "2")))
        if not response or len(response.strip()) < minimum_length:
            return False
        lowered = response.strip().lower()
        invalid_prefixes = ("error:", "api error", "request failed", "service unavailable")
        return not lowered.startswith(invalid_prefixes)
    
    def _call_claude(self, system_prompt: str, user_prompt: str) -> str:
        """
        调用 Claude API
        
        Args:
            system_prompt: 系统提示词
            user_prompt: 用户提示词
        
        Returns:
            生成的回答文本
        """
        client = self._get_claude_client()
        if not client:
            raise RuntimeError("Claude 客户端不可用")
        
        response = client.messages.create(
            model=self.config.claude_model,
            max_tokens=self.config.max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}]
        )
        
        # 提取文本内容
        if response.content and len(response.content) > 0:
            return response.content[0].text
        else:
            raise RuntimeError("Claude 返回空响应")
    
    def _call_openai(
        self, system_prompt: str, user_prompt: str, model_name: Optional[str] = None
    ) -> str:
        """
        调用 OpenAI API
        
        Args:
            system_prompt: 系统提示词
            user_prompt: 用户提示词
        
        Returns:
            生成的回答文本
        """
        client = self._get_openai_client()
        
        requested_model = model_name or self.config.openai_model
        request_kwargs = dict(
            model=requested_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            top_p=self.config.top_p,
        )
        if self.config.seed is not None:
            request_kwargs["seed"] = self.config.seed
        if self.config.disable_thinking:
            request_kwargs["extra_body"] = {"enable_thinking": False}
        elif _model_requires_thinking(requested_model):
            request_kwargs["extra_body"] = {"enable_thinking": True}
            if (
                requested_model.lower().startswith("qwen3.8-max")
                and self.config.thinking_budget is not None
            ):
                request_kwargs["extra_body"]["thinking_budget"] = max(
                    1, int(self.config.thinking_budget)
                )
        if self.config.openai_stream:
            request_kwargs["stream"] = True
            request_kwargs["stream_options"] = {"include_usage": True}
            chunks = client.chat.completions.create(**request_kwargs)
            parts = []
            finish_reason = None
            for chunk in chunks:
                if not chunk.choices:
                    continue
                choice = chunk.choices[0]
                delta = choice.delta
                finish_reason = getattr(choice, "finish_reason", None) or finish_reason
                content_piece = getattr(delta, "content", None)
                if content_piece:
                    parts.append(content_piece)
            if finish_reason == "length":
                raise RuntimeError(
                    "OpenAI-compatible streaming stopped with finish_reason=length"
                )
            content = "".join(parts)
            if content:
                return content.strip()
            raise RuntimeError("OpenAI-compatible provider returned an empty streaming response")
        response = client.chat.completions.create(**request_kwargs)
        
        choice = response.choices[0]
        if getattr(choice, "finish_reason", None) == "length":
            raise RuntimeError(
                "OpenAI-compatible response stopped with finish_reason=length"
            )
        content = choice.message.content
        if content:
            return content.strip()
        else:
            raise RuntimeError("OpenAI 返回空响应")
    
    @property
    def last_provider(self) -> Optional[LLMProvider]:
        """获取上次使用的提供商"""
        return self._last_provider
    
    @property
    def fallback_used(self) -> bool:
        """是否触发了降级"""
        return self._fallback_used
    
    @property
    def fallback_reason(self) -> Optional[str]:
        """降级原因（仅后台日志用）"""
        return self._fallback_reason

    @property
    def last_attempt_count(self) -> int:
        return self._last_attempt_count
    
    def get_model_name(self) -> str:
        """获取当前使用的模型名称"""
        if self._last_provider == LLMProvider.CLAUDE:
            return self.config.claude_model
        elif self._last_provider == LLMProvider.OPENAI:
            return self._last_model_name or self.config.openai_model
        else:
            return "unknown"


# =============================================================================
# 单例模式
# =============================================================================

_client_instance: Optional[UnifiedLLMClient] = None


def get_llm_client(config: Optional[LLMConfig] = None) -> UnifiedLLMClient:
    """
    获取单例 LLM 客户端
    
    Args:
        config: 可选配置，仅在首次调用时生效
    
    Returns:
        UnifiedLLMClient 实例
    """
    global _client_instance
    
    if _client_instance is None:
        _client_instance = UnifiedLLMClient(config)
    
    return _client_instance


def reset_llm_client():
    """重置单例客户端（用于测试）"""
    global _client_instance
    _client_instance = None


# =============================================================================
# CLI 测试
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    # 配置日志
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    
    parser = argparse.ArgumentParser(description="LLM Client 测试工具")
    parser.add_argument("--test", action="store_true", help="运行测试")
    parser.add_argument("--prompt", type=str, default="你好，请用一句话介绍 SSBR 橡胶",
                        help="测试提示词")
    
    args = parser.parse_args()
    
    if args.test:
        print("=" * 60)
        print("LLM Client Test")
        print("=" * 60)
        
        # 显示配置
        config = LLMConfig.from_env()
        print("\n[Config]")
        print(f"   Claude API Key: {'Configured' if config.claude_api_key else 'Not configured'}")
        print(f"   Claude Model: {config.claude_model}")
        print(f"   OpenAI-compatible API Key: {'Configured' if config.openai_api_key else 'Not configured'}")
        print(f"   Provider Base URL: {config.openai_base_url or 'Default'}")
        print(f"   Provider Model: {config.openai_model}")
        print(f"   Fallback: {'Enabled' if config.enable_fallback else 'Disabled'}")
        
        # 测试调用
        print(f"\n[Test Prompt] {args.prompt}")
        print("-" * 60)
        
        try:
            client = UnifiedLLMClient(config)
            response, provider = client.chat(
                system_prompt="你是一位高分子材料专家，请简洁回答。",
                user_prompt=args.prompt
            )
            
            print(f"\n[Response] ({provider.value}):")
            print(response)
            print("-" * 60)
            
            if client.fallback_used:
                print(f"\n[Warning] Fallback triggered: {client.fallback_reason}")
            
            print(f"\n[OK] Test completed, model used: {client.get_model_name()}")
            
        except Exception as e:
            print(f"\n[Error] Test failed: {e}")
    else:
        parser.print_help()
