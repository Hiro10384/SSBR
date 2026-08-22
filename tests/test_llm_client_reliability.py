import sys
from types import SimpleNamespace

from scripts.utils.llm_client import LLMConfig, LLMProvider, UnifiedLLMClient
from scripts.build_direct_english_literature_kb import call_llm


class _ModelFallbackClient(UnifiedLLMClient):
    def __init__(self, config):
        super().__init__(config)
        self.calls = []

    def _call_openai(self, system_prompt, user_prompt, model_name=None):
        self.calls.append(model_name)
        if model_name == "primary-model":
            return ""
        return "usable answer"


def test_empty_primary_response_retries_then_uses_fallback_model():
    config = LLMConfig(
        openai_model="primary-model",
        openai_fallback_models=("fallback-model",),
        max_attempts=2,
        retry_backoff_seconds=0,
    )
    client = _ModelFallbackClient(config)

    answer, provider = client.chat("system", "user")

    assert answer == "usable answer"
    assert provider is LLMProvider.OPENAI
    assert client.calls == ["primary-model", "primary-model", "fallback-model"]
    assert client.fallback_used is True
    assert client.get_model_name() == "fallback-model"


def test_dashscope_request_can_disable_internal_thinking():
    captured = {}

    class _Completions:
        @staticmethod
        def create(**kwargs):
            captured.update(kwargs)
            message = SimpleNamespace(content="answer")
            return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    client = UnifiedLLMClient(
        LLMConfig(openai_model="model", disable_thinking=True)
    )
    client._openai_client = SimpleNamespace(
        chat=SimpleNamespace(completions=_Completions())
    )

    assert client._call_openai("system", "user") == "answer"
    assert captured["extra_body"] == {"enable_thinking": False}


def test_deepseek_v4_flash_enables_default_thinking_mode():
    captured = {}

    class _Completions:
        @staticmethod
        def create(**kwargs):
            captured.update(kwargs)
            message = SimpleNamespace(content="answer")
            return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    client = UnifiedLLMClient(
        LLMConfig(
            openai_model="deepseek-v4-flash-0731",
            disable_thinking=False,
        )
    )
    client._openai_client = SimpleNamespace(
        chat=SimpleNamespace(completions=_Completions())
    )

    assert client._call_openai("system", "user") == "answer"
    assert captured["extra_body"] == {"enable_thinking": True}


def test_qwen38_max_enables_default_thinking_mode():
    captured = {}

    class _Completions:
        @staticmethod
        def create(**kwargs):
            captured.update(kwargs)
            return iter([
                SimpleNamespace(choices=[SimpleNamespace(
                    delta=SimpleNamespace(content="answer", reasoning_content=None),
                    finish_reason="stop",
                )])
            ])

    client = UnifiedLLMClient(
        LLMConfig(
            openai_model="qwen3.8-max",
            openai_stream=True,
            disable_thinking=False,
            thinking_budget=4096,
        )
    )
    client._openai_client = SimpleNamespace(
        chat=SimpleNamespace(completions=_Completions())
    )

    assert client._call_openai("system", "user") == "answer"
    assert captured["extra_body"] == {
        "enable_thinking": True,
        "thinking_budget": 4096,
    }
    assert captured["stream"] is True
    assert captured["stream_options"] == {"include_usage": True}


def test_qwen38_stream_collects_final_answer_but_not_reasoning():
    captured = {}

    class _Completions:
        @staticmethod
        def create(**kwargs):
            captured.update(kwargs)
            return iter([
                SimpleNamespace(
                    choices=[SimpleNamespace(
                        delta=SimpleNamespace(content=None, reasoning_content="private reasoning"),
                        finish_reason=None,
                    )]
                ),
                SimpleNamespace(
                    choices=[SimpleNamespace(
                        delta=SimpleNamespace(content="grounded ", reasoning_content=None),
                        finish_reason=None,
                    )]
                ),
                SimpleNamespace(
                    choices=[SimpleNamespace(
                        delta=SimpleNamespace(content="answer", reasoning_content=None),
                        finish_reason="stop",
                    )]
                ),
                SimpleNamespace(choices=[], usage=SimpleNamespace(total_tokens=42)),
            ])

    client = UnifiedLLMClient(
        LLMConfig(
            openai_model="qwen3.8-max",
            openai_stream=True,
            disable_thinking=False,
            thinking_budget=4096,
        )
    )
    client._openai_client = SimpleNamespace(
        chat=SimpleNamespace(completions=_Completions())
    )

    assert client._call_openai("system", "user") == "grounded answer"
    assert "reasoning_effort" not in captured["extra_body"]
    assert captured["extra_body"]["thinking_budget"] == 4096


def test_qwen38_stream_rejects_length_truncated_answer():
    class _Completions:
        @staticmethod
        def create(**kwargs):
            return iter([
                SimpleNamespace(
                    choices=[SimpleNamespace(
                        delta=SimpleNamespace(content="incomplete", reasoning_content=None),
                        finish_reason="length",
                    )]
                )
            ])

    client = UnifiedLLMClient(
        LLMConfig(openai_model="qwen3.8-max", openai_stream=True)
    )
    client._openai_client = SimpleNamespace(
        chat=SimpleNamespace(completions=_Completions())
    )

    import pytest

    with pytest.raises(RuntimeError, match="length"):
        client._call_openai("system", "user")


def test_generation_client_can_disable_sdk_transport_retries(monkeypatch):
    captured = {}
    sentinel = object()

    class _FakeOpenAIModule:
        @staticmethod
        def OpenAI(**kwargs):
            captured.update(kwargs)
            return sentinel

    monkeypatch.setitem(sys.modules, "openai", _FakeOpenAIModule())
    client = UnifiedLLMClient(
        LLMConfig(
            openai_api_key="test-key",
            openai_model="deepseek-v4-flash-0731",
            transport_max_retries=0,
        )
    )

    assert client._get_openai_client() is sentinel
    assert captured["max_retries"] == 0


def test_direct_ingestion_retries_empty_response_and_uses_fallback(monkeypatch):
    calls = []

    class _Completions:
        @staticmethod
        def create(**kwargs):
            calls.append(kwargs)
            content = "" if kwargs["model"] == "primary-model" else '{"paper": {}, "samples": []}'
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content=content))]
            )

    monkeypatch.setenv("LLM_DISABLE_THINKING", "true")
    monkeypatch.setenv("DIRECT_KB_FALLBACK_MODELS", "fallback-model")
    fake_client = SimpleNamespace(
        chat=SimpleNamespace(completions=_Completions())
    )

    result = call_llm(fake_client, "primary-model", "prompt", 100, 0.1, 2)

    assert result == {"paper": {}, "samples": []}
    assert [item["model"] for item in calls] == [
        "primary-model",
        "primary-model",
        "fallback-model",
    ]
    assert all(item["extra_body"] == {"enable_thinking": False} for item in calls)
