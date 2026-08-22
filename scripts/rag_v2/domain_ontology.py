"""Deterministic bilingual ontology for SSBR comparison and formula evidence."""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from typing import Dict, Iterable, Optional, Tuple


@dataclass(frozen=True)
class SchemeDefinition:
    entity_id: str
    entity_type: str
    label_zh: str
    label_en: str
    aliases: Tuple[str, ...]
    parent_id: Optional[str] = None


@dataclass(frozen=True)
class SchemeResolution:
    entity_id: str
    label: str
    aliases: Tuple[str, ...]
    entity_type: str
    parent_id: Optional[str]
    matched_alias: str = ""
    resolved: bool = True


SCHEMES: Tuple[SchemeDefinition, ...] = (
    SchemeDefinition(
        "functionalization:amino",
        "polymer_functionalization",
        "氨基官能化",
        "amino-functionalized SSBR",
        (
            "氨基",
            "胺基",
            "氨基官能化",
            "胺基官能化",
            "amino",
            "amino-functionalized",
            "amino functionalized",
            "amine-functionalized",
            "dpe-nme2",
            "dpe-nme₂",
            "二甲氨基",
        ),
    ),
    SchemeDefinition(
        "functionalization:epoxy",
        "polymer_functionalization",
        "环氧官能化",
        "Epoxy functionalization",
        (
            "环氧",
            "环氧化",
            "环氧官能化",
            "环氧化 ssbr",
            "环氧化溶聚丁苯橡胶",
            "epoxy",
            "epoxidized ssbr",
            "epoxy-functionalized",
            "epoxy functionalized",
            "essbr",
        ),
    ),
    SchemeDefinition(
        "functionalization:carboxyl",
        "polymer_functionalization",
        "羧基官能化",
        "carboxyl-functionalized SSBR",
        ("羧基", "羧基官能化", "carboxyl", "carboxyl-functionalized", "carboxyl functionalized"),
    ),
    SchemeDefinition(
        "functionalization:hydroxyl",
        "polymer_functionalization",
        "羟基官能化",
        "hydroxyl-functionalized SSBR",
        ("羟基", "羟基官能化", "hydroxyl", "hydroxyl-functionalized", "hydroxyl functionalized"),
    ),
    SchemeDefinition(
        "functionalization:siloxane",
        "polymer_functionalization",
        "硅氧烷官能化",
        "siloxane-functionalized SSBR",
        (
            "硅氧烷",
            "硅氧烷化",
            "硅烷氧基",
            "甲氧基硅烷",
            "siloxane",
            "alkoxysilane",
            "methoxysilane",
            "trimethoxysilane",
        ),
    ),
    SchemeDefinition(
        "functionalization:dual_end",
        "polymer_functionalization",
        "双端官能化",
        "dual-end-functionalized SSBR",
        ("双端官能化", "两端官能化", "双官能团", "alpha omega", "α,ω", "dual-end", "bifunctional ssbr"),
    ),
    SchemeDefinition(
        "coupling:silane",
        "filler_coupling",
        "硅烷偶联剂",
        "silane coupling agent",
        ("硅烷偶联剂", "硅烷处理", "silane coupling", "silane coupling agent", "silane-treated"),
    ),
    SchemeDefinition(
        "coupling:tespt",
        "filler_coupling",
        "TESPT/Si69 偶联",
        "TESPT/Si69 coupling",
        (
            "tespt",
            "si69",
            "si-69",
            "双(三乙氧基硅丙基)四硫化物",
            "bis(3-triethoxysilylpropyl) tetrasulfide",
        ),
        parent_id="coupling:silane",
    ),
    SchemeDefinition(
        "coupling:tespd",
        "filler_coupling",
        "TESPD 偶联",
        "TESPD coupling",
        ("tespd", "双(三乙氧基硅丙基)二硫化物", "bis(3-triethoxysilylpropyl) disulfide"),
        parent_id="coupling:silane",
    ),
    SchemeDefinition(
        "coupling:si363",
        "filler_coupling",
        "Si363 偶联",
        "Si363 coupling",
        ("si363", "si-363"),
        parent_id="coupling:silane",
    ),
    SchemeDefinition(
        "baseline:no_coupling",
        "baseline",
        "无偶联剂体系",
        "no-coupling-agent baseline",
        ("无偶联剂", "不使用偶联剂", "无硅烷", "without coupling agent", "no coupling agent", "no silane"),
    ),
)


SCHEME_BY_ID: Dict[str, SchemeDefinition] = {item.entity_id: item for item in SCHEMES}

SCHEME_LABEL_ZH: Dict[str, str] = {
    "functionalization:hydroxyl": "羟基官能化",
    "functionalization:epoxy": "环氧官能化",
}

SCHEME_EXTRA_ALIASES: Dict[str, Tuple[str, ...]] = {
    "functionalization:hydroxyl": (
        "羟基",
        "羟基官能化",
        "羟基改性",
        "端羟基",
        "端羟基SSBR",
        "羟基封端",
        "羟基化SSBR",
    ),
    "functionalization:epoxy": (
        "环氧",
        "环氧化",
        "环氧官能化",
        "环氧改性",
        "环氧化SSBR",
        "环氧化溶聚丁苯橡胶",
    ),
}


def normalize_domain_text(value: str) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).lower()
    text = text.replace("δ", "delta")
    text = re.sub(r"[\u2010-\u2015_]", "-", text)
    text = re.sub(r"[^0-9a-z\u4e00-\u9fff,+-]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _contains_alias(text: str, alias: str) -> bool:
    normalized_alias = normalize_domain_text(alias)
    if not normalized_alias:
        return False
    if re.fullmatch(r"[0-9a-z+-]+", normalized_alias):
        return bool(
            re.search(
                rf"(?<![0-9a-z]){re.escape(normalized_alias)}(?![0-9a-z])",
                text,
            )
        )
    return normalized_alias in text


def _resolution(definition: SchemeDefinition, label: str, matched_alias: str) -> SchemeResolution:
    aliases = tuple(
        dict.fromkeys(
            (
                label,
                SCHEME_LABEL_ZH.get(definition.entity_id, definition.label_zh),
                definition.label_zh,
                definition.label_en,
                *definition.aliases,
                *SCHEME_EXTRA_ALIASES.get(definition.entity_id, ()),
            )
        )
    )
    return SchemeResolution(
        entity_id=definition.entity_id,
        label=label or definition.label_zh,
        aliases=aliases,
        entity_type=definition.entity_type,
        parent_id=definition.parent_id,
        matched_alias=matched_alias,
        resolved=True,
    )


def resolve_scheme(value: str) -> SchemeResolution:
    label = str(value or "").strip()
    normalized = normalize_domain_text(label)
    matches = []
    for definition in SCHEMES:
        for alias in (
            definition.entity_id,
            SCHEME_LABEL_ZH.get(definition.entity_id, definition.label_zh),
            definition.label_zh,
            definition.label_en,
            *definition.aliases,
            *SCHEME_EXTRA_ALIASES.get(definition.entity_id, ()),
        ):
            if _contains_alias(normalized, alias):
                matches.append((len(normalize_domain_text(alias)), definition, alias))
    if matches:
        _, definition, alias = max(matches, key=lambda item: item[0])
        return _resolution(definition, label, alias)
    digest = hashlib.sha1(normalized.encode("utf-8")).hexdigest()[:12]
    return SchemeResolution(
        entity_id=f"unresolved:{digest}",
        label=label,
        aliases=(label,) if label else (),
        entity_type="unresolved",
        parent_id=None,
        resolved=False,
    )


def entity_ancestors(entity_id: str) -> Tuple[str, ...]:
    output = []
    current = SCHEME_BY_ID.get(entity_id)
    while current and current.parent_id:
        output.append(current.parent_id)
        current = SCHEME_BY_ID.get(current.parent_id)
    return tuple(output)


def entity_matches(left: str, right: str) -> bool:
    if not left or not right:
        return False
    if left == right:
        return True
    return left in entity_ancestors(right) or right in entity_ancestors(left)


def aliases_for_entity(entity_id: str) -> Tuple[str, ...]:
    definition = SCHEME_BY_ID.get(entity_id)
    if not definition:
        return ()
    return tuple(
        dict.fromkeys(
            (
                SCHEME_LABEL_ZH.get(entity_id, definition.label_zh),
                definition.label_zh,
                definition.label_en,
                *definition.aliases,
                *SCHEME_EXTRA_ALIASES.get(entity_id, ()),
            )
        )
    )


def text_supports_entity(text: str, entity_id: str, aliases: Iterable[str] = ()) -> bool:
    normalized = normalize_domain_text(text)
    if entity_id == "functionalization:hydroxyl":
        explicit_patterns = (
            r"羟基(?:官能化|封端|化)\s*(?:ssbr|溶聚丁苯橡胶|聚合物|橡胶)?",
            r"(?:ssbr|溶聚丁苯橡胶|聚合物|橡胶).{0,24}羟基.{0,12}(?:官能化|封端|改性)",
            r"\b(?:hydroxyl|hydroxy)[ -]?(?:functionalized|terminated|modified)\b",
            r"\b(?:ssbr|polymer|rubber).{0,32}(?:hydroxyl|hydroxy).{0,18}(?:functional|terminated|modified)\b",
        )
        return any(re.search(pattern, normalized, re.IGNORECASE) for pattern in explicit_patterns)
    candidates = tuple(aliases) or aliases_for_entity(entity_id)
    return any(_contains_alias(normalized, alias) for alias in candidates if alias)


EVIDENCE_CATEGORY_CUES: Dict[str, Tuple[str, ...]] = {
    "structure_modification": (
        "functional group", "functionalization", "grafting", "epoxidation", "amino",
        "amine", "epoxy", "carboxyl", "hydroxyl", "官能团", "官能化", "改性", "环氧化",
    ),
    "filler_coupling": (
        "silica", "carbon black", "coupling agent", "silane", "tespt", "tespd", "si69",
        "phr", "白炭黑", "炭黑", "偶联剂", "硅烷", "填料",
    ),
    "performance_metrics": (
        "wet grip", "rolling resistance", "tan delta", "payne", "tensile", "elongation",
        "hardness", "modulus", "湿抓", "滚阻", "抓地", "拉伸", "伸长率", "硬度",
    ),
    "mechanism": (
        "interaction", "dispersion", "mechanism", "mixing", "curing", "vulcanization",
        "polymer-filler", "界面作用", "分散", "机理", "混炼", "硫化", "加工条件",
    ),
}


def entity_ids_in_text(text: str, include_ancestors: bool = True) -> Tuple[str, ...]:
    """Extract deterministic canonical entity IDs from bilingual evidence text."""
    found = []
    for definition in SCHEMES:
        if text_supports_entity(text, definition.entity_id):
            found.append(definition.entity_id)
            if include_ancestors:
                found.extend(entity_ancestors(definition.entity_id))
    return tuple(dict.fromkeys(found))


def classify_evidence_categories(text: str, metric_name: str = "") -> Tuple[str, ...]:
    """Classify formula evidence using body text and a structured metric name."""
    normalized = normalize_domain_text(f"{metric_name} {text}")
    categories = []
    for category, cues in EVIDENCE_CATEGORY_CUES.items():
        if any(_contains_alias(normalized, cue) for cue in cues):
            categories.append(category)
    return tuple(categories)
