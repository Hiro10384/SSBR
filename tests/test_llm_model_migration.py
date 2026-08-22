from pathlib import Path

from scripts.utils.llm_client import LLMConfig


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CHINESE_ROOT = PROJECT_ROOT.parent / "SSBR"
GENERATION_MODEL = "qwen3.8-max"
JUDGE_MODEL = "deepseek-v4-pro-0813"
THINKING_BUDGET = "4096"


def _env_values(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def test_english_llm_client_default_uses_qwen38_max() -> None:
    assert LLMConfig().openai_model == GENERATION_MODEL


def test_bilingual_templates_and_active_envs_share_the_generation_contract() -> None:
    for path in (
        PROJECT_ROOT / ".env.example",
        CHINESE_ROOT / ".env.example",
        PROJECT_ROOT / ".env",
        CHINESE_ROOT / ".env",
    ):
        values = _env_values(path)
        assert values["OPENAI_MODEL"] == GENERATION_MODEL
        assert values["RAGAS_OPENAI_MODEL"] == JUDGE_MODEL
        assert values["RAGAS_ENABLE_THINKING"] == "false"
        assert values["LLM_STREAM"] == "true"
        assert values["LLM_DISABLE_THINKING"] == "false"
        assert values["LLM_THINKING_BUDGET"] == THINKING_BUDGET
        assert values["QA_ANSWER_THINKING_BUDGET"] == "4096"
        assert values["QA_SYNTHESIS_THINKING_BUDGET"] == "4096"
        assert values["RAGAS_RESPONSE_TIME_SLA_MS"] == "60000"
        assert values["EVAL_QUESTION_MAX_ATTEMPTS"] == "1"
        assert values["RAGAS_HEATMAP_MIN_SCORE"] == "0.7"
        assert values["LLM_FALLBACK_MODELS"] == ""
        assert values["LLM_ENABLE_FALLBACK"] == "false"
