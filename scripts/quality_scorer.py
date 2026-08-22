"""
Quality scoring for the SSBR RAG QA system.

The current default knowledge base is generated directly from English
literature PDFs. Scores therefore use the English summary.md YAML schema and
the direct-English manifest, while keeping the public QualityScore model
unchanged for QAEngine and Reranker compatibility.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml


SCRIPTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPTS_DIR.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from models import QualityScore


def _load_dotenv() -> None:
    """Load .env without overriding explicit process environment variables."""
    env_path = PROJECT_ROOT / ".env"
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else PROJECT_ROOT / path


_load_dotenv()


def _valid_value(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return True
    if isinstance(value, (list, tuple, set)):
        return any(_valid_value(item) for item in value)
    if isinstance(value, dict):
        return any(_valid_value(item) for item in value.values())

    text = str(value).strip().lower()
    if not text:
        return False
    invalid = {
        "-",
        "n/a",
        "na",
        "none",
        "null",
        "unknown",
        "not reported",
        "not_reported",
        "not applicable",
        "not_applicable",
    }
    return text not in invalid


def _get_nested(data: Dict[str, Any], key_path: str) -> Any:
    current: Any = data
    for key in key_path.split("."):
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def _parse_frontmatter_anywhere(content: str) -> Dict[str, Any]:
    """Parse the first YAML front matter block, even if evidence text precedes it."""
    content = content.lstrip("\ufeff")
    match = re.search(r"(?:^|\n)---\s*\n(.*?)\n---\s*(?:\n|$)", content, flags=re.DOTALL)
    if not match:
        return {}
    try:
        parsed = yaml.safe_load(match.group(1)) or {}
        return parsed if isinstance(parsed, dict) else {}
    except yaml.YAMLError:
        return {}


def _strip_frontmatter(content: str) -> str:
    content = content.lstrip("\ufeff")
    return re.sub(r"(?:^|\n)---\s*\n.*?\n---\s*\n?", "\n", content, count=1, flags=re.DOTALL).strip()


class QualityScorer:
    """
    Sample quality assessment based on English KB completeness.

    Low scores do not exclude samples by themselves, but they reduce rerank
    priority and make weak/rejected samples less likely to drive answers.
    """

    WEIGHTS = {
        "functionalization": 0.30,
        "mechanical": 0.25,
        "thermal": 0.15,
        "dynamic": 0.15,
        "source": 0.15,
    }

    TEXT_PATTERNS = {
        "mechanical": [
            r"\btensile\b",
            r"\belongation at break\b",
            r"\bmodulus\b",
            r"\bstress[-\s]?strain\b",
            r"\btear strength\b",
        ],
        "thermal": [
            r"\bTg\b",
            r"\bglass transition\b",
            r"\bDSC\b",
            r"\bthermal\b",
        ],
        "dynamic": [
            r"\btan\s*delta\b",
            r"\btan\s*δ\b",
            r"\bDMA\b",
            r"\bPayne\b",
            r"\brolling resistance\b",
            r"\bwet[-\s]?skid\b",
        ],
    }

    def __init__(self, cache_path: Optional[str | Path] = None):
        if cache_path is None:
            cache_path = _env_path(
                "RAG_QUALITY_CACHE",
                PROJECT_ROOT / ".cache" / "quality_scores_direct_english.json",
            )
        self.cache_path = Path(cache_path)
        self._cache: Dict[str, QualityScore] = {}
        self._manifest_by_sample = self._load_manifest()
        self._load_cache()

    def _load_manifest(self) -> Dict[str, Dict[str, Any]]:
        manifest_path = _env_path(
            "RAG_KB_MANIFEST",
            _env_path(
                "RAG_INTERPRETATIONS_DIR",
                PROJECT_ROOT / "english_literature_kb" / "interpretations",
            ).parent
            / "manifest"
            / "english_literature_manifest.jsonl",
        )
        records: Dict[str, Dict[str, Any]] = {}
        if not manifest_path.exists():
            return records
        for line in manifest_path.read_text(encoding="utf-8-sig").splitlines():
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            sample_id = str(record.get("sample_id") or "").strip()
            if sample_id:
                records[sample_id] = record
        return records

    def _load_cache(self) -> None:
        if not self.cache_path.exists():
            return
        try:
            data = json.loads(self.cache_path.read_text(encoding="utf-8"))
            for sample_id, score_data in data.get("scores", {}).items():
                self._cache[sample_id] = QualityScore.from_dict(score_data)
        except Exception as exc:
            print(f"Warning: Failed to load quality cache: {exc}")
            self._cache = {}

    def _save_cache(self) -> None:
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "version": "2.0-direct-english",
            "updated_at": datetime.now().isoformat(),
            "cache_path": str(self.cache_path),
            "scores": {
                sample_id: score.to_dict()
                for sample_id, score in sorted(self._cache.items())
            },
        }
        self.cache_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def _manifest_hash_text(self, sample_id: str) -> str:
        record = self._manifest_by_sample.get(sample_id) or {}
        if not record:
            return ""
        relevant = {
            "status": record.get("status"),
            "doi": record.get("doi"),
            "paper_title": record.get("paper_title"),
            "match_method": record.get("match_method"),
            "match_score": record.get("match_score"),
            "notes": record.get("notes"),
        }
        return json.dumps(relevant, ensure_ascii=False, sort_keys=True)

    def _compute_content_hash(self, content: str) -> str:
        return hashlib.md5(content.encode("utf-8")).hexdigest()[:16]

    def compute_sample_hash(self, sample_id: str, content: str) -> str:
        return self._compute_content_hash(f"{content}\n{self._manifest_hash_text(sample_id)}")

    def _score_paths(self, yaml_data: Dict[str, Any], paths: List[Tuple[str, float]]) -> Tuple[float, List[str]]:
        score = 0.0
        missing: List[str] = []
        for path, weight in paths:
            if _valid_value(_get_nested(yaml_data, path)):
                score += weight
            else:
                missing.append(path)
        return min(score, 1.0), missing

    def _text_score(self, body: str, patterns: List[str], weight: float) -> float:
        if not body:
            return 0.0
        lowered = body.lower()
        hits = 0
        for pattern in patterns:
            if re.search(pattern, lowered, flags=re.IGNORECASE):
                hits += 1
        if not patterns:
            return 0.0
        return min(weight, weight * hits / max(1, min(3, len(patterns))))

    def _data_complete(self, yaml_data: Dict[str, Any], key: str) -> bool:
        return bool(_get_nested(yaml_data, f"data_completeness.{key}"))

    def _score_functionalization(self, yaml_data: Dict[str, Any]) -> Tuple[float, List[str]]:
        paths = [
            ("functionalization.is_functionalized", 0.15),
            ("functionalization.type", 0.18),
            ("functionalization.reagent", 0.18),
            ("functionalization.functional_group", 0.18),
            ("functionalization.degree", 0.16),
            ("functionalization.method", 0.15),
        ]
        return self._score_paths(yaml_data, paths)

    def _score_mechanical(self, yaml_data: Dict[str, Any], body: str) -> Tuple[float, List[str]]:
        score = 0.45 if self._data_complete(yaml_data, "mechanical") else 0.0
        score += self._text_score(body, self.TEXT_PATTERNS["mechanical"], 0.55)
        missing = [] if score >= 0.75 else ["data_completeness.mechanical_or_mechanical_evidence"]
        return min(score, 1.0), missing

    def _score_thermal(self, yaml_data: Dict[str, Any], body: str) -> Tuple[float, List[str]]:
        score = 0.45 if self._data_complete(yaml_data, "dsc") else 0.0
        score += self._text_score(body, self.TEXT_PATTERNS["thermal"], 0.55)
        missing = [] if score >= 0.75 else ["data_completeness.dsc_or_Tg_evidence"]
        return min(score, 1.0), missing

    def _score_dynamic(self, yaml_data: Dict[str, Any], body: str) -> Tuple[float, List[str]]:
        completeness = 0.0
        if self._data_complete(yaml_data, "dma"):
            completeness += 0.25
        if self._data_complete(yaml_data, "payne"):
            completeness += 0.20
        score = completeness + self._text_score(body, self.TEXT_PATTERNS["dynamic"], 0.55)
        missing = [] if score >= 0.65 else ["data_completeness.dma_payne_or_dynamic_evidence"]
        return min(score, 1.0), missing

    def _score_source(self, yaml_data: Dict[str, Any], manifest: Dict[str, Any]) -> Tuple[float, List[str]]:
        score = 0.0
        missing: List[str] = []
        if _valid_value(yaml_data.get("doi")):
            score += 0.35
        else:
            missing.append("doi")
        if _valid_value(yaml_data.get("paper_title")):
            score += 0.30
        else:
            missing.append("paper_title")
        if yaml_data.get("source_type") == "english_literature_pdf":
            score += 0.20
        else:
            missing.append("source_type=english_literature_pdf")
        if manifest:
            score += 0.15
        else:
            missing.append("manifest_record")
        return min(score, 1.0), missing

    def _score_thesis(self, sample_id: str, content_hash: str, yaml_data: Dict[str, Any], body: str) -> QualityScore:
        missing: List[str] = []

        metadata_score = 0.0
        for key, weight in [
            ("title", 0.20),
            ("source_sha256", 0.20),
            ("pdf_pages", 0.15),
            ("ssbr_relevance", 0.15),
            ("keywords", 0.15),
            ("author", 0.075),
            ("institution", 0.075),
        ]:
            if _valid_value(yaml_data.get(key)):
                metadata_score += weight
            else:
                missing.append(f"thesis_metadata.{key}")

        systems_count = yaml_data.get("research_system_count")
        relevance = str(yaml_data.get("ssbr_relevance") or "").lower()
        if isinstance(systems_count, int) and systems_count > 0:
            systems_score = 1.0
        elif relevance == "low":
            systems_score = 0.65
        else:
            systems_score = 0.0
            missing.append("research_system_count")

        page_citations = re.findall(r"PDF\s*p\.\s*\d+", body, flags=re.IGNORECASE)
        evidence_labels = re.findall(r"\bL[1-4]\b", body)
        evidence_score = min(1.0, (len(page_citations) / 8) * 0.55 + (len(evidence_labels) / 8) * 0.45)
        if len(page_citations) < 3:
            missing.append("thesis_page_citations")
        if len(evidence_labels) < 3:
            missing.append("thesis_evidence_labels")

        domain_score = 0.0
        thesis_patterns = (
            self.TEXT_PATTERNS["mechanical"]
            + self.TEXT_PATTERNS["thermal"]
            + self.TEXT_PATTERNS["dynamic"]
            + [
                r"\bSSBR\b",
                r"\bS-SBR\b",
                r"\bsolution styrene[-\s]?butadiene rubber\b",
                r"\bsilica\b",
                r"\bfiller\b",
                r"\btire\b",
                r"\btyre\b",
            ]
        )
        domain_score = self._text_score(body, thesis_patterns, 1.0)
        if relevance == "low":
            domain_score = max(domain_score, 0.45)
        if domain_score < 0.35:
            missing.append("thesis_domain_evidence")

        source_score = 0.0
        for key, weight in [("source_pdf", 0.35), ("source_sha256", 0.35), ("knowledge_base", 0.15), ("language", 0.15)]:
            if _valid_value(yaml_data.get(key)):
                source_score += weight
            else:
                missing.append(f"thesis_source.{key}")

        quality = QualityScore(
            sample_id=sample_id,
            functionalization_score=min(metadata_score, 1.0),
            mechanical_score=systems_score,
            thermal_score=evidence_score,
            dynamic_score=domain_score,
            source_score=min(source_score, 1.0),
            missing_fields=missing,
            content_hash=content_hash,
        )
        quality.calculate_overall()
        self._cache[sample_id] = quality
        return quality

    def _rejected_score(self, sample_id: str, content_hash: str, manifest: Dict[str, Any]) -> QualityScore:
        reason = manifest.get("notes") or "manifest status is rejected"
        quality = QualityScore(
            sample_id=sample_id,
            functionalization_score=0.0,
            mechanical_score=0.0,
            thermal_score=0.0,
            dynamic_score=0.0,
            source_score=0.25,
            missing_fields=["kb_status: rejected", f"rejection_reason: {reason}"],
            content_hash=content_hash,
        )
        quality.calculate_overall()
        self._cache[sample_id] = quality
        return quality

    def score(self, sample_id: str, content: str) -> QualityScore:
        content_hash = self.compute_sample_hash(sample_id, content)
        cached = self._cache.get(sample_id)
        if cached and cached.content_hash == content_hash:
            return cached

        yaml_data = _parse_frontmatter_anywhere(content)
        body = _strip_frontmatter(content)
        manifest = self._manifest_by_sample.get(sample_id) or {}
        status = str(manifest.get("status") or "").strip().lower()
        if status == "rejected":
            return self._rejected_score(sample_id, content_hash, manifest)

        if yaml_data.get("knowledge_base") == "thesis":
            return self._score_thesis(sample_id, content_hash, yaml_data, body)

        all_missing: List[str] = []
        func_score, missing = self._score_functionalization(yaml_data)
        all_missing.extend(missing)
        mech_score, missing = self._score_mechanical(yaml_data, body)
        all_missing.extend(missing)
        thermal_score, missing = self._score_thermal(yaml_data, body)
        all_missing.extend(missing)
        dynamic_score, missing = self._score_dynamic(yaml_data, body)
        all_missing.extend(missing)
        source_score, missing = self._score_source(yaml_data, manifest)
        all_missing.extend(missing)

        if status == "partial":
            all_missing.append("kb_status: partial")

        quality = QualityScore(
            sample_id=sample_id,
            functionalization_score=func_score,
            mechanical_score=mech_score,
            thermal_score=thermal_score,
            dynamic_score=dynamic_score,
            source_score=source_score,
            missing_fields=all_missing,
            content_hash=content_hash,
        )
        quality.calculate_overall()
        self._cache[sample_id] = quality
        return quality

    def batch_score(
        self,
        samples: List[Dict[str, str]],
        use_cache: bool = True,
    ) -> Dict[str, QualityScore]:
        results: Dict[str, QualityScore] = {}
        for sample in samples:
            sample_id = sample.get("sample_id", "")
            content = sample.get("content", "")
            if not sample_id or not content:
                continue
            if use_cache:
                cached = self._cache.get(sample_id)
                if cached and cached.content_hash == self.compute_sample_hash(sample_id, content):
                    results[sample_id] = cached
                    continue
            results[sample_id] = self.score(sample_id, content)
        return results

    def save_scores(self) -> None:
        self._save_cache()

    def get_cached_score(self, sample_id: str) -> Optional[QualityScore]:
        return self._cache.get(sample_id)

    def get_stats(self) -> Dict[str, Any]:
        if not self._cache:
            return {"total": 0, "cache_path": str(self.cache_path)}
        scores = list(self._cache.values())
        overall_scores = [score.overall_score for score in scores]
        rejected_count = sum(
            1
            for score in scores
            if any(field.startswith("kb_status: rejected") for field in score.missing_fields)
        )
        return {
            "total": len(scores),
            "avg_score": sum(overall_scores) / len(overall_scores),
            "min_score": min(overall_scores),
            "max_score": max(overall_scores),
            "high_quality_count": sum(1 for score in overall_scores if score >= 0.7),
            "medium_quality_count": sum(1 for score in overall_scores if 0.5 <= score < 0.7),
            "low_quality_count": sum(1 for score in overall_scores if score < 0.5),
            "rejected_count": rejected_count,
            "cache_path": str(self.cache_path),
        }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Quality Scorer Utility")
    parser.add_argument("--stats", action="store_true", help="Show cache statistics")
    parser.add_argument("--sample", type=str, help="Score a specific sample by ID")
    args = parser.parse_args()

    scorer = QualityScorer()

    if args.stats:
        stats = scorer.get_stats()
        print("Quality Scores Statistics")
        print(f"  Total samples: {stats.get('total', 0)}")
        if stats.get("total", 0) > 0:
            print(f"  Average score: {stats.get('avg_score', 0):.2%}")
            print(f"  Score range: {stats.get('min_score', 0):.2%} - {stats.get('max_score', 0):.2%}")
            print(f"  High quality: {stats.get('high_quality_count', 0)}")
            print(f"  Medium quality: {stats.get('medium_quality_count', 0)}")
            print(f"  Low quality: {stats.get('low_quality_count', 0)}")
            print(f"  Rejected: {stats.get('rejected_count', 0)}")
        print(f"  Cache path: {stats.get('cache_path')}")
    elif args.sample:
        interpretations_dir = _env_path(
            "RAG_INTERPRETATIONS_DIR",
            PROJECT_ROOT / "english_literature_kb" / "interpretations",
        )
        summary_path = interpretations_dir / args.sample / "summary.md"
        if summary_path.exists():
            content = summary_path.read_text(encoding="utf-8")
            score = scorer.score(args.sample, content)
            print(f"Quality Score for {args.sample}:")
            print(f"  Overall: {score.overall_score:.2%}")
            print(f"  Functionalization: {score.functionalization_score:.2%}")
            print(f"  Mechanical: {score.mechanical_score:.2%}")
            print(f"  Thermal: {score.thermal_score:.2%}")
            print(f"  Dynamic: {score.dynamic_score:.2%}")
            print(f"  Source: {score.source_score:.2%}")
            if score.missing_fields:
                print(f"  Missing/status: {', '.join(score.missing_fields)}")
        else:
            print(f"Sample {args.sample} not found at {summary_path}")
    else:
        parser.print_help()
