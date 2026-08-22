"""
Answer Generator Module for RAG QA System

This module generates natural language answers using LLM APIs
based on retrieved and reranked samples.

支持的模型提供商（按优先级）：
1. Claude 3.5 Sonnet (优先，需要 ANTHROPIC_API_KEY)
2. qwen3.8-max（默认 OpenAI 兼容生成模型）

配置方式：
- 设置 ANTHROPIC_API_KEY 启用 Claude
- 设置 OPENAI_API_KEY 作为降级或默认选项
- Claude 不可用时自动降级到 OpenAI
"""

import os
import re
import time
import logging
import unicodedata
from typing import List, Optional, Dict, Any
from pathlib import Path

# Import from project modules
import sys
sys.path.insert(0, str(Path(__file__).parent))

from models import (
    RankedResult, GeneratedAnswer, Citation, 
    AnswerType, ConfidenceLevel, determine_confidence
)
from utils.prompt_templates import (
    get_system_prompt, build_user_prompt, AnswerType as PromptAnswerType
)
from utils.exceptions import GenerationError, handle_generation_error
from utils.llm_client import UnifiedLLMClient, LLMConfig, LLMProvider
from utils.evidence_packer import EvidencePacker, validate_answer_against_packets
from utils.claim_grounding import validate_claim_grounding
from rag_v2.evidence_context import (
    evidence_dimension_coverage,
    selected_evidence_items,
    selected_evidence_packets,
)
from rag_v2.answer_contract import (
    build_document_evidence_packets,
    ensure_answer_obligation_coverage,
    render_answer_obligation_prompt,
    render_minimal_sufficient_answer,
)
from rag_v2.presentation import render_user_citations

logger = logging.getLogger(__name__)


class AnswerGenerator:
    """
    Generate natural language answers using LLM APIs.
    
    This class handles:
    - Building prompts from ranked results
    - Calling LLM API (Claude 优先, OpenAI 降级)
    - Extracting and validating citations
    - Post-processing answers
    
    Usage:
        generator = AnswerGenerator()
        answer = generator.generate(query, ranked_results, answer_type)
        print(f"使用模型: {answer.model_used}")
    """
    
    DEFAULT_MAX_TOKENS = 800
    DEFAULT_TEMPERATURE = 0.0
    DEFAULT_TIMEOUT = 30
    
    def __init__(
        self,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        temperature: float = DEFAULT_TEMPERATURE,
        timeout: float = DEFAULT_TIMEOUT,
        llm_config: Optional[LLMConfig] = None,
        locale: Optional[str] = None,
    ):
        """
        Initialize AnswerGenerator.
        
        Args:
            max_tokens: Maximum tokens in response
            temperature: Sampling temperature
            timeout: API timeout in seconds
            llm_config: LLM 配置，默认从环境变量加载
        """
        self.max_tokens = int(os.environ.get("QA_MAX_TOKENS", max_tokens))
        self.temperature = float(os.environ.get("QA_TEMPERATURE", temperature))
        self.timeout = float(os.environ.get("LLM_TIMEOUT", timeout))
        self.model_timeout = max(
            1.0,
            float(os.environ.get("QA_ANSWER_MODEL_TIMEOUT", "22")),
        )
        self.model_max_attempts = max(
            1,
            int(os.environ.get("QA_GENERATION_MODEL_MAX_ATTEMPTS", "1")),
        )
        self.transport_max_retries = max(
            0,
            int(os.environ.get("QA_GENERATION_TRANSPORT_MAX_RETRIES", "0")),
        )
        resolved_locale = (locale or os.environ.get("SSBR_LOCALE", "zh")).strip().lower()
        self.locale = "en" if resolved_locale.startswith("en") else "zh"
        
        # 初始化统一 LLM 客户端
        if llm_config is None:
            llm_config = LLMConfig.from_env()
            llm_config.max_tokens = self.max_tokens
            llm_config.temperature = self.temperature
            llm_config.timeout = self.timeout
        llm_config.thinking_budget = max(
            1,
            int(os.environ.get(
                "QA_ANSWER_THINKING_BUDGET",
                str(llm_config.thinking_budget or 4096),
            )),
        )
        
        llm_config.timeout = min(float(llm_config.timeout), self.model_timeout)
        llm_config.max_attempts = min(
            int(llm_config.max_attempts),
            self.model_max_attempts,
        )
        llm_config.transport_max_retries = self.transport_max_retries
        self._llm_client = UnifiedLLMClient(llm_config)
        self._last_provider: Optional[LLMProvider] = None
    
    def generate(
        self,
        query: str,
        ranked_results: List[RankedResult],
        answer_type: AnswerType,
        evidence_packets: Optional[List[Any]] = None,
        answer_context: Optional[Any] = None,
    ) -> GeneratedAnswer:
        """
        Generate answer based on ranked results.
        
        Args:
            query: User's original query
            ranked_results: Reranked sample results
            answer_type: Type of answer to generate
        
        Returns:
            GeneratedAnswer object
        """
        start_time = time.time()
        if answer_context is not None and answer_context.sufficiency.status == "insufficient":
            generation_time_ms = int((time.time() - start_time) * 1000)
            answer_text = self._build_insufficient_evidence_answer(answer_context)
            return GeneratedAnswer(
                answer_text=answer_text,
                answer_type=AnswerType.GUIDANCE,
                citations=[],
                confidence=ConfidenceLevel.LOW,
                query=query,
                source_samples=[],
                generation_time_ms=generation_time_ms,
                model_used="rag-v2-sufficiency-gate",
                evidence_packets=[],
                post_generation_validation={
                    "valid": True,
                    "blocked_by_sufficiency": True,
                    "sufficiency": answer_context.sufficiency.to_dict(),
                },
            )
        
        # Convert answer type for prompt templates
        prompt_answer_type = PromptAnswerType(answer_type.value)
        
        # Build prompts
        system_prompt = get_system_prompt(prompt_answer_type) + "\n\n" + self._output_language_instruction()
        
        # 使用 SampleAggregator 提取结构化元数据
        from synthesis.aggregator import SampleAggregator
        aggregator = SampleAggregator()
        evidence_packer = EvidencePacker()
        evidence_packets = evidence_packets or evidence_packer.pack(ranked_results)
        packet_by_id = {packet.qualified_id: packet for packet in evidence_packets}
        
        # Prepare samples for prompt with structured metadata
        samples_for_prompt = []
        for r in ranked_results:
            # 从 content 中提取结构化元数据
            summary = aggregator.extract_summary(
                sample_id=r.sample_id,
                content=r.content,
                similarity=r.similarity,
                quality_score=r.quality_score,
                source_type=r.source_type,
                source_label=r.source_label,
                document_title=r.document_title,
                summary_path=r.summary_path,
                metadata=r.metadata,
            )
            
            # 合并结构化元数据和证据包内容
            packet = packet_by_id.get(r.qualified_id)
            sample_dict = {
                'sample_id': r.sample_id,
                'content': packet.to_prompt_content() if packet else r.content,
                'similarity': r.similarity,
                'quality_score': r.quality_score,
                'source_type': summary.source_type,
                'source_label': summary.source_label,
                'document_title': summary.document_title,
                'institution': summary.institution,
                'evidence_pages': summary.evidence_pages,
                'numeric_evidence_eligible': summary.numeric_evidence_eligible,
                # 添加结构化元数据字段
                'functional_group': summary.functional_group,
                'functionalization_degree': summary.functionalization_degree,
                'reagent': summary.reagent,
                'method': summary.method,
                'doi': summary.doi,
                'first_author': summary.first_author,
                'year': summary.year,
                'tensile_strength': summary.tensile_strength,
                'elongation': summary.elongation,
                'tg': summary.tg,
                'evidence_packet': packet.to_dict() if packet else {},
            }
            samples_for_prompt.append(sample_dict)
        
        user_prompt = build_user_prompt(query, samples_for_prompt, prompt_answer_type)
        if answer_context is not None:
            user_prompt = self._attach_rag_v2_context(user_prompt, answer_context)
        
        try:
            # 使用统一 LLM 客户端调用 (Claude 优先, OpenAI 降级)
            answer_text, provider = self._llm_client.chat(
                system_prompt=system_prompt,
                user_prompt=user_prompt
            )
            self._last_provider = provider
            
            # 记录降级日志（仅后台可见）
            if self._llm_client.fallback_used:
                logger.warning(
                    f"LLM 降级触发: Claude → OpenAI, 原因: {self._llm_client.fallback_reason}"
                )
            
        except Exception as e:
            raise GenerationError(
                f"LLM API call failed: {str(e)[:200]}",
                original_error=e
            )
        
        generation_time_ms = int((time.time() - start_time) * 1000)
        
        # Extract citations from answer
        citations = self._extract_citations(answer_text, ranked_results)
        
        # Validate citations
        valid_citations = self._validate_citations(citations, ranked_results)
        
        # Post-process answer
        answer_text = self._post_process_answer(answer_text, answer_type)
        validation = validate_answer_against_packets(answer_text, evidence_packets)
        if answer_context is not None and not validation["valid"]:
            answer_text = self._build_validation_blocked_answer(answer_context, validation)
            validation = validate_answer_against_packets(answer_text, evidence_packets)
            validation["validation_blocked_original"] = True
        if not validation["valid"]:
            logger.warning(
                "生成答案包含证据包未直接支持的数值: %s",
                validation["unsupported_numbers"],
            )
        
        # Determine confidence level
        avg_quality = sum(r.quality_score for r in ranked_results) / len(ranked_results) if ranked_results else 0
        confidence = determine_confidence(answer_type, avg_quality)
        
        return GeneratedAnswer(
            answer_text=answer_text,
            answer_type=answer_type,
            citations=valid_citations,
            confidence=confidence,
            query=query,
            source_samples=[r.sample_id for r in ranked_results],
            generation_time_ms=generation_time_ms,
            model_used=self._llm_client.get_model_name(),
            evidence_packets=[
                packet.to_dict() if hasattr(packet, "to_dict") else packet
                for packet in evidence_packets
            ],
            post_generation_validation=validation,
        )

    def generate_from_context(self, context: Any) -> GeneratedAnswer:
        """Generate a v2 answer from AnswerContext only."""

        self.locale = getattr(self, "locale", "en")
        start_time = time.time()
        evidence_items = selected_evidence_items(context) or list(context.evidence_pool.items)
        evidence_packets = selected_evidence_packets(context) or [item.to_dict() for item in evidence_items]
        if context.sufficiency.status == "insufficient" or not evidence_items:
            return GeneratedAnswer(
                answer_text=self._build_insufficient_evidence_answer(context),
                answer_type=AnswerType.GUIDANCE,
                citations=[],
                confidence=ConfidenceLevel.LOW,
                query=context.query,
                source_samples=[],
                generation_time_ms=int((time.time() - start_time) * 1000),
                model_used="evidence-bound-static",
                evidence_packets=evidence_packets,
                post_generation_validation={
                    "valid": True,
                    "blocked_by_sufficiency": True,
                    "sufficiency": context.sufficiency.to_dict(),
                },
            )

        system_prompt = (
            "You are the SSBR RAG v2 evidence-bound answer generator. "
            "Use only the evidence items provided by the user. "
            "Every factual, numeric, comparative, or formulation claim must cite an evidence_id. "
            "Cover every required answer obligation and, for multi-document questions, explicitly state "
            "the supported relationship between the documents. "
            "Do not invent ratios, temperatures, percentages, properties, or superiority conclusions. "
            "If the sufficiency report blocks a claim type, state the evidence boundary instead."
            " Produce the minimum sufficient answer: state the direct answer first, cover required obligations once, "
            "and omit optional background, duplicated evidence, internal evidence-quality labels, and raw table markup. "
            "For multiple documents, organize the answer by common ground, differences/evidence roles, applicability "
            "boundaries, and one compact set of key evidence per document."
            f" {self._output_language_instruction()}"
        )
        user_prompt = (
            f"Question: {context.query}\n\n"
            f"Task type: {context.query_plan.task_type}\n"
            f"Question type: {context.query_plan.question_type}\n"
            f"Sufficiency: {context.sufficiency.to_dict()}\n"
            f"Citation requirements: {context.citation_requirements}\n\n"
            "Evidence pool:\n"
            f"{context.structured_evidence_summary}\n\n"
            f"{render_answer_obligation_prompt(context, locale=self.locale)}\n\n"
            "Answer with concise Markdown. Cite evidence_id values in square brackets."
        )
        generation_error: Optional[str] = None
        used_model_failure_fallback = False
        try:
            answer_text, provider = self._llm_client.chat(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
            )
            self._last_provider = provider
            if not str(answer_text or "").strip():
                raise RuntimeError("LLM returned an empty response")
        except Exception as exc:
            generation_error = type(exc).__name__
            used_model_failure_fallback = True
            answer_text = self._build_grounding_fallback(context, evidence_items)
        answer_type = AnswerType.DIRECT if context.sufficiency.status == "sufficient" else AnswerType.REFERENCE
        confidence = ConfidenceLevel.HIGH if context.sufficiency.status == "sufficient" else ConfidenceLevel.MEDIUM
        citations = [
            self._citation_from_evidence_item(item)
            for item in evidence_items
            if getattr(item, "citation_key", None)
        ]
        answer_text = self._post_process_answer(answer_text, answer_type)
        answer_text, completeness = ensure_answer_obligation_coverage(
            answer_text,
            context=context,
            evidence_items=evidence_items,
            locale=self.locale,
        )
        validation = validate_answer_against_packets(answer_text, evidence_packets)
        grounding = validate_claim_grounding(answer_text, evidence_packets)
        initial_grounding = dict(grounding)
        repair_grounding: Optional[Dict[str, Any]] = None
        repair_attempted = False
        repair_strategy = "none"
        if (
            not used_model_failure_fallback
            and (not validation["valid"] or not grounding["valid"])
        ):
            repair_attempted = True
            repair_strategy = "deterministic_evidence_projection"
            # The accepted answer path below is the same deterministic,
            # evidence-complete projection. A second remote-model repair was
            # always discarded by that projection, so perform the validated
            # repair directly without another network call.
            answer_text = self._build_grounding_fallback(context, evidence_items)
            answer_text = self._post_process_answer(answer_text, answer_type)
            answer_text, completeness = ensure_answer_obligation_coverage(
                answer_text,
                context=context,
                evidence_items=evidence_items,
                locale=self.locale,
            )
            validation = validate_answer_against_packets(answer_text, evidence_packets)
            grounding = validate_claim_grounding(answer_text, evidence_packets)
            repair_grounding = dict(grounding)
        if not validation["valid"] or not grounding["valid"]:
            answer_text = self._build_grounding_fallback(context, evidence_items)
            answer_text, completeness = ensure_answer_obligation_coverage(
                answer_text,
                context=context,
                evidence_items=evidence_items,
                locale=self.locale,
            )
            validation = validate_answer_against_packets(answer_text, evidence_packets)
            grounding = validate_claim_grounding(answer_text, evidence_packets)
            grounding["used_evidence_excerpt_fallback"] = True
        # A response can be perfectly cited yet still omit an explicit answer
        # obligation (for example a benefits section repaired to a blank
        # bullet).  Completeness is a hard acceptance condition just like
        # grounding: rebuild from the same question-directed packets, with no
        # additional model call, whenever required facts remain absent.
        empty_required_section = bool(
            re.search(
                r"(?im)^#{2,6}\s*(?:收益|benefits?)\s*$\s*[-*]?\s*(?=^#{1,6}\s|\Z)",
                answer_text,
            )
        )
        if (
            completeness.get("missing_after")
            or completeness.get("missing_outcomes_after")
            or empty_required_section
        ):
            fallback_answer = self._build_grounding_fallback(context, evidence_items)
            if fallback_answer:
                answer_text = fallback_answer
                answer_text, completeness = ensure_answer_obligation_coverage(
                    answer_text,
                    context=context,
                    evidence_items=evidence_items,
                    locale=self.locale,
                )
                validation = validate_answer_against_packets(answer_text, evidence_packets)
                grounding = validate_claim_grounding(answer_text, evidence_packets)
                # This is a local, evidence-preserving completeness projection,
                # not a remote-model failure. Preserve the true model-failure
                # state so strict evaluation retries only actual model faults.
                grounding["used_evidence_excerpt_fallback"] = used_model_failure_fallback
        validation["claim_grounding"] = grounding
        validation["answer_obligation_coverage"] = completeness
        validation["generation_error"] = generation_error
        validation["used_evidence_bounded_fallback"] = used_model_failure_fallback or bool(
            grounding.get("used_evidence_excerpt_fallback")
        )
        validation["initial_claim_grounding"] = initial_grounding
        if repair_grounding is not None:
            validation["repair_claim_grounding"] = repair_grounding
        validation["grounding_repair_attempted"] = repair_attempted
        validation["grounding_repair_strategy"] = repair_strategy
        validation["model_latency_policy"] = {
            "timeout_seconds": getattr(self, "model_timeout", None),
            "max_attempts": getattr(self, "model_max_attempts", None),
            "transport_max_retries": getattr(self, "transport_max_retries", None),
        }
        noisy_answer = bool(
            re.search(
                r"(?im)(?:\|\s*(?:性能或结构指标|metric)\s*\||\bSYS-\d+\b|\breported\b|^#{2,6}\s*$|Required evidence completion|必需证据补充)",
                answer_text,
            )
        )
        task_type = str(getattr(context.query_plan, "task_type", "answer") or "answer")
        length_limit = 1800 if self.locale == "en" else 1200
        if task_type == "synthesize":
            length_limit = 2200 if self.locale == "en" else 1600
        rebuild_minimal = bool(
            task_type in {"answer", "synthesize"}
            or used_model_failure_fallback
            or generation_error
            or repair_attempted
            or noisy_answer
            or len(str(answer_text or "")) > length_limit
        )
        minimal_diagnostics: Dict[str, Any] = {}
        minimal_accepted = False
        if rebuild_minimal:
            minimal_answer, minimal_diagnostics = render_minimal_sufficient_answer(
                context=context,
                evidence_items=evidence_items,
                locale=self.locale,
            )
            if minimal_answer:
                candidate_answer, candidate_completeness = ensure_answer_obligation_coverage(
                    minimal_answer,
                    context=context,
                    evidence_items=evidence_items,
                    locale=self.locale,
                )
                candidate_validation = validate_answer_against_packets(candidate_answer, evidence_packets)
                candidate_grounding = validate_claim_grounding(candidate_answer, evidence_packets)
                if candidate_validation["valid"] and candidate_grounding["valid"]:
                    answer_text = candidate_answer
                    completeness = candidate_completeness
                    validation = candidate_validation
                    grounding = candidate_grounding
                    grounding["used_evidence_excerpt_fallback"] = used_model_failure_fallback
                    minimal_accepted = True
        validation["claim_grounding"] = grounding
        validation["answer_obligation_coverage"] = completeness
        validation["minimal_answer_projection"] = {
            **minimal_diagnostics,
            "attempted": rebuild_minimal,
            "accepted": minimal_accepted,
        }
        validation["generation_error"] = generation_error
        validation["used_evidence_bounded_fallback"] = used_model_failure_fallback or bool(
            grounding.get("used_evidence_excerpt_fallback")
        )
        validation["grounding_repair_attempted"] = repair_attempted
        validation["grounding_repair_strategy"] = repair_strategy
        validation["model_latency_policy"] = {
            "timeout_seconds": getattr(self, "model_timeout", None),
            "max_attempts": getattr(self, "model_max_attempts", None),
            "transport_max_retries": getattr(self, "transport_max_retries", None),
        }
        answer_text = render_user_citations(answer_text, evidence_items, locale=self.locale)
        return GeneratedAnswer(
            answer_text=answer_text,
            answer_type=answer_type,
            citations=citations,
            confidence=confidence,
            query=context.query,
            source_samples=sorted({item.qualified_id for item in evidence_items if item.qualified_id}),
            generation_time_ms=int((time.time() - start_time) * 1000),
            model_used=self._llm_client.get_model_name(),
            evidence_packets=evidence_packets,
            post_generation_validation=validation,
        )

    def _repair_grounded_answer(
        self,
        *,
        draft: str,
        context: Any,
        evidence_items: List[Any],
        grounding_issues: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Use the configured full model once to remove unsupported claims."""

        allowed_ids = [str(getattr(item, "evidence_id", "")) for item in evidence_items]
        system_prompt = (
            "You are an evidence-grounding editor. Rewrite the draft using only the supplied evidence. "
            "Every factual, numeric, comparative, mechanistic, process, benefit, or limitation claim "
            "must end with one or more allowed evidence IDs in square brackets. Remove unsupported claims; "
            "never add facts, values, materials, conditions, citations, or recommendations. "
            f"{self._output_language_instruction()}"
        )
        user_prompt = (
            f"Question:\n{context.query}\n\n"
            f"Allowed evidence IDs: {allowed_ids}\n\n"
            f"Evidence:\n{context.structured_evidence_summary}\n\n"
            f"Validator feedback to fix exactly:\n{self._grounding_repair_feedback(grounding_issues)}\n\n"
            f"Draft to repair:\n{draft}\n\n"
            "Return only the repaired Markdown answer."
        )
        repaired, provider = self._llm_client.chat(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )
        self._last_provider = provider
        return repaired

    @staticmethod
    def _grounding_repair_feedback(grounding_issues: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        issues = dict(grounding_issues or {})
        numeric = issues.get("numeric_validation", {})
        return {
            "uncited_claims": list(issues.get("uncited_claims", []) or []),
            "invalid_citations": list(issues.get("invalid_citations", []) or []),
            "unsupported_numbers": list(
                numeric.get("unsupported_numbers", [])
                if isinstance(numeric, dict)
                else []
            ),
            "allowed_evidence_ids": list(issues.get("valid_evidence_ids", []) or []),
        }

    def _build_grounding_fallback(self, context: Any, evidence_items: List[Any]) -> str:
        """Return compact, query-relevant evidence after model repair fails."""

        packet_answer = self._build_document_packet_fallback(context, evidence_items)
        if packet_answer:
            return packet_answer

        heading = "## Evidence-bound answer" if self.locale == "en" else "## 证据约束回答"
        query = str(getattr(context, "query", "") or "")
        query_plan = getattr(context, "query_plan", None)
        selection_diagnostics = dict(
            getattr(context, "context_selection_diagnostics", {}) or {}
        )
        facets = list(
            selection_diagnostics.get("request_facets")
            or getattr(query_plan, "request_facets", [])
            or []
        )
        required_fields = list(getattr(query_plan, "required_fields", []) or [])
        candidates: List[Dict[str, Any]] = []

        facet_cues = {
            "mechanism": ("mechanism", "interaction", "reaction", "机理", "相互作用", "反应"),
            "process_conditions": (
                "condition", "temperature", "time", "ratio", "polymerization", "end-capping",
                "条件", "温度", "时间", "摩尔比", "聚合", "封端", "℃", "/li", "thf/",
            ),
            "efficiency": ("efficiency", "conversion", "yield", "效率", "转化率", "收率", "%"),
            "quantitative_effect": ("%", "mpa", "phr", "tan", "℃", "cm3", "nm"),
            "dynamic_performance": (
                "tan", "payne", "wet grip", "rolling resistance", "动态", "湿抓", "滚动阻力",
            ),
            "benefits": ("benefit", "improve", "reduce", "enhance", "优势", "改善", "提高", "降低"),
            "limitations": (
                "limitation", "drawback", "trade-off", "限制", "局限", "副反应", "黏度", "粘度",
            ),
            "preparation": (
                "preparation", "synthesis", "polymerization", "epoxidation", "peroxide", "formic acid",
                "制备", "合成", "聚合", "环氧化", "过氧化氢", "甲酸",
            ),
            "application": ("application", "composite", "silica", "应用", "复合材料", "白炭黑"),
            "formulation_boundaries": ("formulation", "claim", "phr", "wt%", "配方", "权利要求", "范围"),
        }

        def field_cue_values(field: Any) -> tuple[str, ...]:
            normalized = unicodedata.normalize("NFKC", str(field or "")).casefold()
            if "functionalization degree" in normalized or "epoxy degree" in normalized:
                return ("functionalization degree", "epoxy degree", "epoxidation degree", "环氧度", "官能化程度")
            if "temperature" in normalized:
                return ("temperature", "温度", "°c", "℃")
            if normalized == "time" or "reaction time" in normalized:
                return ("reaction time", "time", "小时", "分钟", " h", " min")
            if "solvent" in normalized:
                return ("solvent", "toluene", "cyclopentane", "溶剂", "甲苯", "环戊烷")
            if "initiator" in normalized:
                return ("initiator", "引发剂")
            if "tensile strength" in normalized:
                return ("tensile strength", "拉伸强度", "mpa")
            if "elongation" in normalized:
                return ("elongation", "断裂伸长率")
            if normalized == "tg" or "glass transition" in normalized:
                return ("glass transition", "tg", "玻璃化转变")
            if "tan" in normalized:
                return ("tan", "损耗因子")
            if "payne" in normalized:
                return ("payne", "填料网络")
            if "mooney" in normalized:
                return ("mooney", "门尼", "黏度", "粘度")
            return (normalized,) if normalized else ()

        route_reagent_cues = (
            "h2o2", "hcooh", "hydrogen peroxide", "formic acid", "performic acid",
            "过氧化氢", "甲酸", "过氧甲酸",
        )

        def clean_ocr(value: Any, *, preserve_structural_lines: bool = False) -> str:
            text = unicodedata.normalize("NFKC", str(value or ""))
            text = re.sub(r"\[不可识别符号[^\]]*\]", " ", text)
            text = re.sub(r"\[(?:unrecognizable|illegible)[^\]]*\]", " ", text, flags=re.IGNORECASE)
            text = re.sub(r"\[本页无可提取文本[^\]]*\]", " ", text)
            if "Matched evidence:" in text:
                text = text.split("Matched evidence:", 1)[1]
            if "命中证据:" in text:
                text = text.split("命中证据:", 1)[1]
            text = re.sub(r"(\d)\s*[.．]\s*(\d)", r"\1.\2", text)
            text = re.sub(r"(\d)\s*[^A-Za-z0-9\s]{1,2}\s*[Cc]\b", r"\1 ℃", text)
            text = re.sub(r"(\d)\s*℃", r"\1 ℃", text)
            text = re.sub(
                r"(?i)((?:POSS|DPE|THF)\s*/\s*Li\s*=\s*)[lI]\s*\.\s*[lI]",
                r"\g<1>1.1",
                text,
            )
            text = re.sub(r"\s+([,，。；;:%％])", r"\1", text)
            text = text.replace("％", "%")
            text = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", text)
            # PDF text extraction inserts visual line wraps inside ordinary
            # sentences.  Join those wraps before sentence segmentation so a
            # temperature on one line and its ratio on the next stay together.
            if preserve_structural_lines:
                text = re.sub(r"[ \t]*\n+[ \t]*", "\n", text)
            else:
                text = re.sub(r"\s*\n+\s*", " ", text)
            return re.sub(r"[ \t]+", " ", text).strip()

        def terms(value: str) -> set[str]:
            normalized = value.casefold()
            output = set(re.findall(r"[a-z0-9%./-]{2,}", normalized))
            for run in re.findall(r"[\u4e00-\u9fff]+", normalized):
                output.update(run[index:index + 2] for index in range(max(0, len(run) - 1)))
            return output

        query_terms = terms(query)
        requested_cues: List[str] = []
        for facet in facets:
            if facet != "recommendation":
                requested_cues.extend(facet_cues.get(str(facet), ()))
        for field in required_fields:
            requested_cues.extend(field_cue_values(field))

        for item_index, item in enumerate(evidence_items):
            evidence_id = str(getattr(item, "evidence_id", "") or "").strip()
            metadata = dict(getattr(item, "metadata", {}) or {})
            is_canonical_summary = (
                metadata.get("generation_context")
                == "accepted_localized_canonical_summary"
            )
            document_key = "::".join(
                (
                    str(getattr(item, "source_type", "") or "").casefold(),
                    str(getattr(item, "qualified_id", "") or evidence_id).casefold(),
                )
            )
            raw_text = clean_ocr(
                metadata.get("generation_evidence_text")
                or getattr(item, "evidence_text", ""),
                preserve_structural_lines=is_canonical_summary,
            )
            if not evidence_id or not raw_text:
                continue
            segments = re.split(r"(?<=[。！？!?；;])\s*|\n+", raw_text)
            for segment_index, raw_segment in enumerate(segments):
                segment = re.sub(r"\s+", " ", raw_segment).strip(" -|：:")
                if len(segment) < 12 or segment in {"补充摘要", "Supplementary summary"}:
                    continue
                lowered = segment.casefold()
                cue_hits = sum(1 for cue in requested_cues if str(cue).casefold() in lowered)
                query_hits = len(query_terms & terms(segment))
                numeric_bonus = 2 if re.search(
                    r"\d(?:\.\d+)?\s*(?:%|℃|mpa|phr|cm3|nm)", lowered
                ) else 0
                facet_scores = {
                    facet: sum(
                        1
                        for cue in facet_cues.get(str(facet), ())
                        if str(cue).casefold() in lowered
                    )
                    for facet in facets
                    if facet != "recommendation"
                }
                field_scores = {
                    str(field): sum(
                        1
                        for cue in field_cue_values(field)
                        if cue and cue.casefold() in lowered
                    )
                    for field in required_fields
                }
                # Bare mentions of "end-capping" are weak process evidence;
                # explicit temperatures, time, polymerization and ratios are
                # what should win a condition-oriented fallback.
                if "process_conditions" in facet_scores:
                    facet_scores["process_conditions"] += 2 * sum(
                        1
                        for cue in ("℃", "temperature", "分钟", " min", "聚合", "/li", "thf/")
                        if cue in lowered
                    )
                score = cue_hits * 5 + query_hits + numeric_bonus
                if score <= 0:
                    continue
                if len(segment) > 420:
                    segment = segment[:420].rsplit(" ", 1)[0].rstrip("，,;；")
                candidates.append(
                    {
                        "score": score,
                        "item_index": item_index,
                        "segment_index": segment_index,
                        "evidence_id": evidence_id,
                        "document_key": document_key,
                        "qualified_id": str(getattr(item, "qualified_id", "") or evidence_id),
                        "text": segment,
                        "query_hits": query_hits,
                        "numeric_bonus": numeric_bonus,
                        "facet_scores": facet_scores,
                        "field_scores": field_scores,
                        "route_reagent_score": sum(
                            1 for cue in route_reagent_cues if cue.casefold() in lowered
                        ),
                        "is_canonical_summary": is_canonical_summary,
                        "facets": {
                            facet
                            for facet in facets
                            if facet != "recommendation"
                            and any(
                                str(cue).casefold() in lowered
                                for cue in facet_cues.get(str(facet), ())
                            )
                        },
                    }
                )

        summary_rows = [row for row in candidates if row["is_canonical_summary"]]
        summary_reagent_documents: set[str] = set()
        if summary_rows:
            summary_facets = {
                facet for row in summary_rows
                for facet, score in row["facet_scores"].items() if score > 0
            }
            summary_fields = {
                field for row in summary_rows
                for field, score in row["field_scores"].items() if score > 0
            }
            summary_reagent_documents = {
                row["document_key"] for row in summary_rows
                if row["route_reagent_score"] > 0
            }

            def adds_uncovered_dimension(row: Dict[str, Any]) -> bool:
                if row["is_canonical_summary"]:
                    return True
                novel_facet = any(
                    score > 0 and facet not in summary_facets
                    for facet, score in row["facet_scores"].items()
                )
                novel_field = any(
                    score > 0 and field not in summary_fields
                    for field, score in row["field_scores"].items()
                )
                novel_reagent = (
                    row["route_reagent_score"] > 0
                    and row["document_key"] not in summary_reagent_documents
                )
                return novel_facet or novel_field or novel_reagent

            candidates = [row for row in candidates if adds_uncovered_dimension(row)]

        candidates.sort(
            key=lambda row: (
                -int(row["is_canonical_summary"]),
                -row["score"],
                row["item_index"],
                row["segment_index"],
            )
        )
        chosen: List[Dict[str, Any]] = []
        seen_text: set[str] = set()
        document_order = list(dict.fromkeys(row["document_key"] for row in candidates))
        max_chosen = 12 if len(document_order) > 1 else 5

        def choose(row: Optional[Dict[str, Any]]) -> None:
            if not row or len(chosen) >= max_chosen:
                return
            key = re.sub(r"\W+", "", row["text"].casefold())
            if key and key not in seen_text:
                chosen.append(row)
                seen_text.add(key)

        active_facets = [facet for facet in facets if facet != "recommendation"]
        # Give every selected document a voice before filling dimensions. This
        # is essential for complementarity questions where one source covers
        # preparation and another covers application/limitations.
        for document_key in document_order:
            choose(next((row for row in candidates if row["document_key"] == document_key), None))
        if "preparation" in active_facets:
            for document_key in document_order:
                reagent_rows = sorted(
                    (
                        row for row in candidates
                        if row["document_key"] == document_key
                        and row["route_reagent_score"] > 0
                    ),
                    key=lambda row: (
                        -int(row["is_canonical_summary"]),
                        -row["route_reagent_score"],
                        -row["query_hits"],
                        row["item_index"],
                        row["segment_index"],
                    ),
                )
                choose(reagent_rows[0] if reagent_rows else None)
        # Cover concrete query-plan fields before broad semantic facets.  This
        # prevents generic mechanism/application passages from crowding out an
        # exact temperature, tensile, degree, or viscosity row.
        def field_priority(field: Any) -> tuple[int, str]:
            normalized = unicodedata.normalize("NFKC", str(field or "")).casefold()
            priorities = (
                "functionalization degree", "tensile strength", "mooney",
                "temperature", "time", "solvent", "elongation", "payne", "tan", "tg",
            )
            for index, marker in enumerate(priorities):
                if marker in normalized or (marker == "tg" and normalized == "tg"):
                    return index, normalized
            return len(priorities), normalized

        for field in sorted(required_fields, key=field_priority):
            field_name = str(field)
            normalized_field = unicodedata.normalize("NFKC", field_name).casefold()
            preparation_field = any(
                marker in normalized_field
                for marker in ("functionalization degree", "temperature", "time", "solvent", "initiator")
            )
            field_candidates = [
                row for row in candidates
                if row["field_scores"].get(field_name, 0) > 0
            ]
            if preparation_field and summary_reagent_documents:
                preferred = [
                    row for row in field_candidates
                    if row["document_key"] in summary_reagent_documents
                ]
                if preferred:
                    field_candidates = preferred
            ranked_for_field = sorted(
                field_candidates,
                key=lambda row: (
                    -int(row["is_canonical_summary"]),
                    -row["field_scores"].get(field_name, 0),
                    -row["numeric_bonus"],
                    -row["query_hits"],
                    row["item_index"],
                    row["segment_index"],
                ),
            )
            quota = 3 if "functionalization degree" in normalized_field else 1
            added = sum(
                1 for row in chosen
                if row["field_scores"].get(field_name, 0) > 0
                and (
                    not preparation_field
                    or not summary_reagent_documents
                    or row["document_key"] in summary_reagent_documents
                )
            )
            for row in ranked_for_field:
                if added >= quota:
                    break
                before = len(chosen)
                choose(row)
                if len(chosen) > before:
                    added += 1
                if len(chosen) >= max_chosen:
                    break
        for facet in active_facets:
            for document_key in document_order:
                already_selected_ids = {row["evidence_id"] for row in chosen}
                ranked_for_facet = sorted(
                    (
                        row
                        for row in candidates
                        if row["document_key"] == document_key
                        and row["facet_scores"].get(facet, 0) > 0
                        and (
                            facet != "process_conditions"
                            or row["facet_scores"].get(facet, 0) >= 3
                        )
                    ),
                    key=lambda row: (
                        0 if row["evidence_id"] in already_selected_ids else 1,
                        -int(row["is_canonical_summary"]),
                        -row["facet_scores"].get(facet, 0),
                        -row["query_hits"],
                        -row["numeric_bonus"],
                        row["item_index"],
                        row["segment_index"],
                    ),
                )
                choose(ranked_for_facet[0] if ranked_for_facet else None)
        if not active_facets:
            for row in candidates[:3]:
                choose(row)

        lines = [heading, ""]
        for document_key in document_order:
            document_rows = [row for row in chosen if row["document_key"] == document_key]
            if not document_rows:
                continue
            qualified_id = document_rows[0]["qualified_id"]
            visible_id = qualified_id.split("::", 1)[-1]
            lines.append(f"### {visible_id}")
            lines.extend(
                f"- {row['text']} [{row['evidence_id']}]"
                for row in document_rows
            )
        if not chosen:
            lines.append(
                "- No directly usable evidence was selected."
                if self.locale == "en"
                else "- 当前未选出可直接使用的证据。"
            )
        answer, _diagnostics = ensure_answer_obligation_coverage(
            "\n".join(lines),
            context=context,
            evidence_items=evidence_items,
            locale=self.locale,
        )
        return answer

    def _build_document_packet_fallback(
        self,
        context: Any,
        evidence_items: List[Any],
    ) -> str:
        """Compose a concise extractive answer from the same per-document packets."""

        if not evidence_items or any(
            not str(getattr(item, "qualified_id", "") or "").strip()
            for item in evidence_items
        ):
            return ""
        locale = getattr(self, "locale", "zh")
        canonical_documents = {
            str(getattr(item, "qualified_id", "") or "")
            for item in evidence_items
            if dict(getattr(item, "metadata", {}) or {}).get("generation_context")
            == "accepted_localized_canonical_summary"
        }
        packet_items = [
            item
            for item in evidence_items
            if not canonical_documents
            or str(getattr(item, "qualified_id", "") or "") not in canonical_documents
            or dict(getattr(item, "metadata", {}) or {}).get("generation_context")
            == "accepted_localized_canonical_summary"
        ]
        minimal_answer, minimal_diagnostics = render_minimal_sufficient_answer(
            context=context,
            evidence_items=packet_items,
            locale=locale,
        )
        self._last_minimal_answer_diagnostics = minimal_diagnostics
        if minimal_answer:
            return minimal_answer
        diagnostics = dict(
            getattr(context, "context_selection_diagnostics", {}) or {}
        )
        packets = build_document_evidence_packets(
            packet_items,
            query=str(getattr(context, "query", "") or ""),
            diagnostics=diagnostics,
            locale=locale,
            max_chars_per_document=1800,
            max_units_per_document=10,
        )
        if not packets:
            return ""
        heading = "## Evidence-bound answer" if locale == "en" else "## 证据约束回答"
        lines = [heading, ""]
        role_labels = {
            "en": {
                "mechanism": "Mechanism",
                "process_conditions": "Process conditions",
                "efficiency": "Efficiency",
                "quantitative_effect": "Quantitative effect",
                "dynamic_performance": "Dynamic performance",
                "benefits": "Benefit",
                "limitations": "Limitation",
                "preparation": "Preparation",
                "application": "Application",
                "formulation_boundaries": "Formulation boundary",
                "dispersion": "Dispersion",
            },
            "zh": {
                "mechanism": "机理",
                "process_conditions": "工艺条件",
                "efficiency": "效率",
                "quantitative_effect": "量化效果",
                "dynamic_performance": "动态性能",
                "benefits": "收益",
                "limitations": "局限",
                "preparation": "制备",
                "application": "应用",
                "formulation_boundaries": "配方边界",
                "dispersion": "分散",
            },
        }
        label_map = role_labels["en" if locale == "en" else "zh"]
        for packet in packets:
            qualified_id = str(packet.get("qualified_id") or "")
            visible_id = qualified_id.split("::", 1)[-1]
            title = str(packet.get("document_title") or "").strip()
            if title and title.casefold() not in {
                qualified_id.casefold(), visible_id.casefold()
            }:
                visible_id = title
            elif not visible_id and title:
                visible_id = title
            if not visible_id:
                source_type = str(packet.get("source_type") or "document").strip().title()
                visible_id = source_type if source_type else "Document"
            lines.append(f"### {visible_id}")
            dimensions = list(
                (packet.get("metadata") or {}).get("question_evidence_dimensions")
                if isinstance(packet.get("metadata"), dict)
                else []
            )
            packet_lines = [
                line for line in str(packet.get("evidence_text") or "").splitlines()
                if line.strip()
            ]
            for line in packet_lines:
                matched = [
                    dimension
                    for dimension in dimensions
                    if evidence_dimension_coverage(
                        line,
                        request_facets=(dimension,),
                    )["facets"]
                    or (
                        dimension == "mechanism"
                        and re.search(
                            r"(?:发生|参与|进行|通过).{0,12}反应|(?:基|group|silica|silanol).{0,16}反应|\breact(?:s|ed|ing)?\s+with\b|\breaction\s+(?:forms|creates|builds)",
                            line,
                            flags=re.IGNORECASE,
                        )
                    )
                ]
                label = " / ".join(label_map.get(value, value) for value in matched[:2])
                if label and line.lstrip().startswith("-"):
                    lines.append(re.sub(r"^(\s*-\s*)", rf"\1{label}: ", line, count=1))
                else:
                    lines.append(line)
        answer, _diagnostics = ensure_answer_obligation_coverage(
            "\n".join(lines),
            context=context,
            evidence_items=packet_items,
            locale=locale,
        )
        return answer

    def _citation_from_evidence_item(self, item: Any) -> Citation:
        metadata = getattr(item, "metadata", {}) or {}
        sample_id = (
            getattr(item, "qualified_id", None)
            or getattr(item, "sample_id", None)
            or metadata.get("sample_id")
            or metadata.get("qualified_id")
            or getattr(item, "citation_key", "")
        )
        document_title = (
            getattr(item, "document_title", None)
            or metadata.get("document_title")
            or metadata.get("paper_title")
            or metadata.get("title")
            or sample_id
        )
        page = getattr(item, "page", None) or metadata.get("page") or metadata.get("page_evidence")
        evidence_pages = [str(page)] if page else []

        return Citation(
            sample_id=str(sample_id),
            data_type=str(getattr(item, "claim_type", None) or "evidence"),
            citation_text=getattr(item, "citation_key", None),
            source_type=str(getattr(item, "source_type", None) or metadata.get("source_type") or "journal"),
            document_title=str(document_title) if document_title else None,
            evidence_pages=evidence_pages,
        )

    def _attach_rag_v2_context(self, user_prompt: str, answer_context: Any) -> str:
        sufficiency = answer_context.sufficiency
        return "\n\n".join(
            [
                user_prompt,
                "## Strict RAG v2 evidence contract",
                "Use only the fused evidence items below. Do not invent numeric values, units, ratios, temperatures, pages, citations, or sample facts.",
                f"Evidence sufficiency status: {sufficiency.status}",
                f"Missing requirements: {', '.join(sufficiency.missing_requirements) or 'none'}",
                f"Blocked claim types: {', '.join(sufficiency.blocked_claim_types) or 'none'}",
                "If evidence is partial, answer only within the supported boundary and explicitly state the missing evidence.",
                "If a claim is not supported by an evidence item, do not include it.",
                "## Fused evidence pool",
                answer_context.structured_evidence_summary or "No fused evidence.",
                "## Output language",
                self._output_language_instruction(),
            ]
        )

    def _output_language_instruction(self) -> str:
        return (
            "Write user-visible prose in English; preserve chemical symbols, units, and source facts."
            if getattr(self, "locale", "en") == "en"
            else "用户可见说明使用规范中文；化学符号、单位和来源事实保持不变。"
        )

    def _build_insufficient_evidence_answer(self, answer_context: Any) -> str:
        missing = ", ".join(answer_context.sufficiency.missing_requirements) or "required evidence"
        if self.locale == "en":
            return (
                "The retrieved evidence is insufficient for a definitive conclusion.\n\n"
                f"- Evidence status: {answer_context.sufficiency.status}\n"
                f"- Missing requirements: {missing}\n"
                "- Supported scope: the knowledge base currently lacks sufficient traceable evidence; do not add numeric values, formulation ratios, or superiority claims."
            )
        return (
            "当前检索证据不足，不能给出确定结论。\n\n"
            f"- 证据状态: {answer_context.sufficiency.status}\n"
            f"- 缺失要求: {missing}\n"
            "- 可回答范围: 只能说明知识库当前未提供足够的可追溯证据；不能补写具体数值、配方比例或优劣结论。"
        )

    def _build_validation_blocked_answer(self, answer_context: Any, validation: Dict[str, Any]) -> str:
        unsupported_count = len(validation.get("unsupported_numbers", []))
        missing = ", ".join(answer_context.sufficiency.missing_requirements) or "none"
        if self.locale == "en":
            return (
                "RAG v2 blocked the generated answer because it contained numbers not directly supported by the evidence pool.\n\n"
                f"- Unsupported number count: {unsupported_count}\n"
                f"- Evidence sufficiency: {answer_context.sufficiency.status}\n"
                f"- Missing requirements: {missing}\n"
                "- Conclusion: only an evidence-bound explanation can be provided."
            )
        return (
            "RAG v2 数值校验已阻断原始生成答案，因为其中包含证据池未直接支持的数值。\n\n"
            f"- 被阻断数值数量: {unsupported_count}\n"
            f"- 证据充分性: {answer_context.sufficiency.status}\n"
            f"- 缺失要求: {missing}\n"
            "- 结论: 当前只能基于已检索证据做边界说明，不能输出上述未支持数值。"
        )
    
    def generate_guidance(self, query: str) -> GeneratedAnswer:
        """
        Generate guidance answer when no relevant samples found.
        
        Args:
            query: User's original query
        
        Returns:
            GeneratedAnswer with GUIDANCE type
        """
        return self.generate(query, [], AnswerType.GUIDANCE)
    
    def _extract_citations(
        self,
        answer_text: str,
        ranked_results: List[RankedResult]
    ) -> List[Citation]:
        """
        Extract citations from generated answer text.
        
        Looks for patterns like [SSBR-002], [SSBR-015] in the text.
        
        Args:
            answer_text: Generated answer text
            ranked_results: Source samples for citation metadata
        
        Returns:
            List of Citation objects
        """
        citations = []
        for sample in ranked_results:
            metadata = sample.metadata or {}
            citation_text = self._extract_citation_text(sample.content)
            evidence_pages = sorted(set(
                re.findall(r"PDF\s*p\.\d+", sample.content, re.IGNORECASE)
            ))
            if sample.source_type == "thesis":
                author = metadata.get("author", "未知作者")
                institution = metadata.get("institution", "未知机构")
                year = metadata.get("year", "未知年份")
                title = sample.document_title or metadata.get("document_title", "")
                page_text = "；".join(evidence_pages[:6])
                citation_text = (
                    f"{author}. 《{title}》. {institution}, {year}"
                    + (f". {page_text}" if page_text else "")
                )
            citations.append(Citation(
                sample_id=sample.sample_id,
                data_type="综合数据",  # Default type
                doi=self._extract_doi(sample.content),
                citation_text=citation_text,
                source_type=sample.source_type,
                document_title=sample.document_title,
                evidence_pages=evidence_pages,
            ))
        return citations
    
    def _extract_doi(self, content: str) -> Optional[str]:
        """Extract DOI from sample content."""
        if not content:
            return None
        
        # Pattern for DOI
        doi_pattern = r'(?:DOI|doi)[：:]\s*(10\.\d{4,}/[^\s\n]+)'
        match = re.search(doi_pattern, content)
        if match:
            return match.group(1).rstrip('.,;')
        
        # Alternative pattern
        doi_pattern2 = r'(10\.\d{4,}/[^\s\n]+)'
        match = re.search(doi_pattern2, content)
        if match:
            return match.group(1).rstrip('.,;')
        
        return None
    
    def _extract_citation_text(self, content: str) -> Optional[str]:
        """Extract citation text from sample content."""
        if not content:
            return None
        
        # Look for citation in YAML front matter or text
        citation_pattern = r'(?:引文|citation|cite)[：:]\s*([^\n]+)'
        match = re.search(citation_pattern, content, re.IGNORECASE)
        if match:
            return match.group(1).strip()
        return None
    
    def _validate_citations(
        self,
        citations: List[Citation],
        ranked_results: List[RankedResult]
    ) -> List[Citation]:
        """
        Validate citations against source samples.
        
        Only keep citations that reference actual source samples.
        
        Args:
            citations: Extracted citations
            ranked_results: Source samples
        
        Returns:
            List of valid citations
        """
        valid_sample_ids = {r.sample_id for r in ranked_results}
        
        valid_citations = []
        for citation in citations:
            if citation.sample_id in valid_sample_ids:
                valid_citations.append(citation)
            # Invalid citations are silently dropped (per data-model.md spec)
        
        return valid_citations
    
    def _post_process_answer(
        self,
        answer_text: str,
        answer_type: AnswerType
    ) -> str:
        """
        Post-process generated answer.
        
        - Remove any sample IDs that may have leaked through
        - Ensure proper formatting
        - Add reference disclaimer for REFERENCE type
        - Check length constraints
        
        Args:
            answer_text: Raw generated answer
            answer_type: Type of answer
        
        Returns:
            Processed answer text
        """
        # 防御 None 输入
        if not answer_text:
            return "Unable to generate an answer. Please try again later." if self.locale == "en" else "无法生成回答，请稍后重试。"
        
        # Clean up whitespace
        answer_text = answer_text.strip()
        
        # 移除所有样本 ID 引用（用户界面不应显示内部 ID）
        # 匹配格式：[SSBR-XXX]、（样本 SSBR-XXX）、SSBR-XXX 等
        answer_text = re.sub(r'\[SSBR-\d+\]', '', answer_text)
        answer_text = re.sub(r'[（(]样本\s*SSBR-\d+[）)]', '', answer_text)
        scheme_label = "the scheme" if self.locale == "en" else "该方案"
        thesis_label = "the thesis" if self.locale == "en" else "该学位论文"
        answer_text = re.sub(r'样本\s*SSBR-\d+', scheme_label, answer_text)
        answer_text = re.sub(r'SSBR-\d+\s*样本', scheme_label, answer_text)
        # 单独出现的 SSBR-XXX（带编号格式）
        answer_text = re.sub(r'(?<!\w)SSBR-\d{3}(?!\w)', scheme_label, answer_text)
        # Canonical visible IDs such as THESIS-035 are public citations; only
        # long hexadecimal ingestion IDs are internal implementation details.
        answer_text = re.sub(r'\[THESIS-[A-F0-9]{8,}\]', thesis_label, answer_text)
        answer_text = re.sub(r'(?<!\w)THESIS-[A-F0-9]{8,}(?!\w)', thesis_label, answer_text)
        
        # 清理行内多余空格（保留换行符，只处理同一行内的多个连续空格）
        answer_text = re.sub(r'[^\S\n]+', ' ', answer_text)  # 只替换非换行的空白字符
        answer_text = re.sub(r' ([，。、；：])', r'\1', answer_text)
        
        # 清理多余的空行（超过2个连续空行变成2个）
        answer_text = re.sub(r'\n{3,}', '\n\n', answer_text)
        
        # For REFERENCE type, ensure disclaimer is present
        if answer_type == AnswerType.REFERENCE:
            if self.locale == "en":
                if "for reference" not in answer_text.lower() and "⚠️" not in answer_text:
                    answer_text = "⚠️ **For reference only; direct literature relevance is medium.**\n\n" + answer_text
            elif "仅供参考" not in answer_text and "⚠️" not in answer_text:
                answer_text = "⚠️ **以下内容仅供参考，检索相关性中等**\n\n" + answer_text
        
        return answer_text
    
    def generate_fallback(self, query: str, error: Exception) -> GeneratedAnswer:
        """
        Generate fallback response when generation fails.
        
        Args:
            query: User's original query
            error: The exception that caused failure
        
        Returns:
            Fallback GeneratedAnswer
        """
        fallback_text = handle_generation_error(error)
        
        return GeneratedAnswer(
            answer_text=fallback_text,
            answer_type=AnswerType.GUIDANCE,
            citations=[],
            confidence=ConfidenceLevel.LOW,
            query=query,
            source_samples=[],
            generation_time_ms=0,
            model_used="fallback"
        )


# =============================================================================
# Singleton instance for reuse
# =============================================================================

_generator_instance: Optional[AnswerGenerator] = None


def get_answer_generator(**kwargs) -> AnswerGenerator:
    """
    Get singleton AnswerGenerator instance.
    
    Args:
        **kwargs: Arguments to pass to AnswerGenerator constructor
    
    Returns:
        AnswerGenerator instance
    """
    global _generator_instance
    
    if _generator_instance is None:
        _generator_instance = AnswerGenerator(**kwargs)
    
    return _generator_instance


# =============================================================================
# CLI for testing
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    # 配置日志
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    
    parser = argparse.ArgumentParser(description="Answer Generator Utility")
    parser.add_argument("--test", action="store_true",
                        help="Run a simple test")
    parser.add_argument("--query", type=str,
                        help="Test with a specific query")
    
    args = parser.parse_args()
    
    if args.test or args.query:
        print("Testing Answer Generator...")
        print("=" * 60)
        
        # 显示 LLM 配置
        config = LLMConfig.from_env()
        print(f"📋 LLM 配置:")
        print(f"   Claude API Key: {'已配置' if config.claude_api_key else '未配置'}")
        print(f"   OpenAI API Key: {'已配置' if config.openai_api_key else '未配置'}")
        print(f"   降级策略: {'启用' if config.enable_fallback else '禁用'}")
        print("=" * 60)
        
        # Create test ranked results
        test_results = [
            RankedResult(
                sample_id="SSBR-002",
                original_rank=1,
                rerank_score=0.85,
                final_rank=1,
                similarity=0.75,
                quality_score=0.9,
                content="""# SSBR-002 综合档案

## 官能化信息
- 官能化试剂: 3-氨基丙基三乙氧基硅烷
- 官能化程度: 高
- 核心官能团: -NH2

## 性能数据
- 拉伸强度: 18.5 MPa
- 断裂伸长率: 450%
- Tg: -25°C

## 文献来源
DOI: 10.1016/j.polymer.2023.001
"""
            )
        ]
        
        query = args.query or "如何改善白炭黑分散性？"
        
        generator = AnswerGenerator()
        
        try:
            answer = generator.generate(
                query=query,
                ranked_results=test_results,
                answer_type=AnswerType.DIRECT
            )
            
            print(f"\n📝 Query: {query}")
            print(f"\n📄 Answer ({answer.answer_type.value}):")
            print("-" * 50)
            print(answer.answer_text)
            print("-" * 50)
            print(f"\n⏱️ Generation time: {answer.generation_time_ms}ms")
            print(f"🤖 Model used: {answer.model_used}")
            print(f"🔗 Citations: {[c.sample_id for c in answer.citations]}")
            print(f"📊 Confidence: {answer.confidence.value}")
            
            # 显示降级信息（如果有）
            if generator._llm_client.fallback_used:
                print(f"\n⚠️ 降级触发: {generator._llm_client.fallback_reason}")
            
        except Exception as e:
            print(f"❌ Error: {e}")
    
    else:
        parser.print_help()
