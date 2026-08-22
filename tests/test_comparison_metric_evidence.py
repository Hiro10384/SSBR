from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from rag_v2.comparison_analysis import (
    build_comparison_analysis,
    render_comparison_analysis,
    validate_comparison_claims,
)
from rag_v2.comparison_metric_evidence import (
    detect_comparison_metrics,
    normalize_comparison_text,
    recover_comparison_metric_evidence,
)
from rag_v2.presentation import render_user_citations


HYDROXYL = "functionalization:hydroxyl"
EPOXY = "functionalization:epoxy"


def _seed_item(document_id: str = "Thesis-024") -> dict:
    return {
        "evidence_id": "ev-a1b2c3d4",
        "chunk_id": "seed",
        "qualified_id": f"thesis::{document_id}",
        "source_type": "thesis",
        "claim_type": "comparison",
        "metric_name": None,
        "value": None,
        "unit": None,
        "condition": None,
        "page": "PDF p.117",
        "citation_key": "ev-a1b2c3d4",
        "evidence_text": (
            "本研究制备了链中羟基官能化溶聚丁苯橡胶SSBR-g-MPL和SSBR-g-MHL。"
        ),
        "numeric_evidence_eligible": False,
        "entity_ids": [HYDROXYL],
        "evidence_categories": ["mechanism"],
        "metadata": {
            "document_title": "点击化学法改性丁二烯/苯乙烯聚合物及纳米复合材料的性能研究",
        },
    }


def _write_package(root: Path, document_id: str, full_text: str) -> None:
    package = root / "thesis" / document_id
    package.mkdir(parents=True)
    (package / "full_text.md").write_text(full_text, encoding="utf-8")
    (package / "summary_zh.md").write_text("# 羟基官能化SSBR研究", encoding="utf-8")
    (package / "summary_en.md").write_text(
        "# Hydroxyl-functionalized SSBR study", encoding="utf-8"
    )
    (package / "record.json").write_text(
        json.dumps(
            {
                "visible_id": document_id,
                "library": "thesis",
                "title": "点击化学法改性丁二烯/苯乙烯聚合物及纳米复合材料的性能研究",
                "title_en": "Click-chemistry modification of butadiene/styrene polymers",
                "author": "高伟",
                "year": 2019,
                "institution": "北京化工大学",
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


def test_compare_only_normalizer_recognizes_fullwidth_and_ocr_metric_forms() -> None:
    text = normalize_comparison_text(
        "羟基官能化SSBR的扯断伸长率降低，Ｐａｙｎｅ效应减弱；"
        "动态力学测试中０ °Ｃ的 tan S 增大，６０ °Ｃ的 tan S 降低。"
    )

    assert set(detect_comparison_metrics(text)) >= {
        "elongation_at_break",
        "payne_effect",
        "tan_delta_0c",
        "tan_delta_60c",
    }
    assert detect_comparison_metrics("tan S is a sample label without temperature context") == []


def test_recovery_restores_six_hydroxyl_metrics_only_from_confirmed_document(
    tmp_path: Path,
) -> None:
    full_text = """
<!-- PDF_PAGE:120 -->
## PDF p.120
本研究的链中羟基官能化SSBR-g-MPL和SSBR-g-MHL复合材料中，扯断伸长率降低，拉伸强度有所下降。
<!-- PDF_PAGE:123 -->
## PDF p.123
羟基官能化SSBR-g-MPL和SSBR-g-MHL的玻璃化温度升高；0℃的tan S增大，60℃的tan S随接枝密度增加而降低。
<!-- PDF_PAGE:125 -->
## PDF p.125
羟基官能化SSBR-g-MPL改善白炭黑分散，Payne效应降低；随着羟基含量继续增加，Payne效应又有所增大。
"""
    _write_package(tmp_path, "Thesis-024", full_text)
    _write_package(
        tmp_path,
        "Thesis-999",
        "<!-- PDF_PAGE:9 -->\n## PDF p.9\n羟基官能化SSBR的拉伸强度提高。",
    )
    pool = {"items": [_seed_item()]}
    analysis = build_comparison_analysis(
        pool, ["hydroxyl functionalization", "epoxy functionalization"]
    )

    recovered, diagnostics = recover_comparison_metric_evidence(
        pool,
        analysis,
        batch_root=tmp_path,
    )

    metrics = {
        metric
        for item in recovered
        for metric in item.metadata.get("comparison_metrics", [])
    }
    assert metrics == {
        "elongation_at_break",
        "tensile_strength",
        "glass_transition_temperature",
        "tan_delta_0c",
        "tan_delta_60c",
        "payne_effect",
    }
    assert {item.qualified_id for item in recovered} == {"Thesis-024"}
    assert all(item.entity_ids == [HYDROXYL] for item in recovered)
    assert diagnostics["recovered_by_scheme"][HYDROXYL] == 6


def test_comprehensive_candidate_replaces_page_less_metric_hits_with_experimental_pages(
    tmp_path: Path,
) -> None:
    _write_package(
        tmp_path,
        "Thesis-024",
        """
<!-- PDF_PAGE:120 -->
## PDF p.120
本研究的羟基官能化SSBR-g-MPL体系中，扯断伸长率和拉伸强度降低。
<!-- PDF_PAGE:122 -->
## PDF p.122
羟基官能化SSBR-g-MPL的DMTA曲线表明玻璃化转变温度（Tg）升高，0℃ tan S增大，60℃ tan S降低。
<!-- PDF_PAGE:125 -->
## PDF p.125
羟基官能化SSBR-g-MPL的Payne效应先降低，高接枝密度下回升。
<!-- PDF_PAGE:128 -->
## PDF p.128
羟基官能化SSBR-g-MPL通过氢键增强橡胶-填料界面作用。
<!-- PDF_PAGE:129 -->
## PDF p.129
羟基官能化SSBR-g-MPL的网络结构影响分析与机理小结。
""",
    )
    metric_names = [
        "elongation at break",
        "tensile strength",
        "Tg",
        "Payne effect",
        "tan delta at 0 C",
        "tan delta at 60 C",
    ]
    items = []
    for index, metric_name in enumerate(metric_names):
        item = _seed_item()
        item.update(
            evidence_id=f"ev-page-less-{index}",
            page="",
            metric_name=metric_name,
            evidence_text=f"羟基官能化SSBR-g-MPL报告了{metric_name}。",
        )
        items.append(item)
    pool = {"items": items}
    initial = build_comparison_analysis(pool, ["羟基官能化", "环氧官能化"])

    recovered, _ = recover_comparison_metric_evidence(
        pool,
        initial,
        batch_root=tmp_path,
        candidate_items=[
            {
                "qualified_id": "thesis::Thesis-024",
                "content": "本研究制备羟基官能化SSBR-g-MPL并测试其复合材料性能。",
                "metadata": {"comparison_arm": HYDROXYL},
            }
        ],
    )

    assert {item.page for item in recovered} >= {
        "PDF p.120",
        "PDF p.122",
        "PDF p.125",
    }
    recovered_metrics = {
        metric
        for item in recovered
        for metric in item.metadata.get("comparison_metrics", [])
    }
    assert recovered_metrics >= {
        "elongation_at_break",
        "tensile_strength",
        "glass_transition_temperature",
        "payne_effect",
        "tan_delta_0c",
        "tan_delta_60c",
    }


def test_verified_hydroxyl_tables_create_closed_numeric_metric_records(
    tmp_path: Path,
) -> None:
    _write_package(
        tmp_path,
        "Thesis-024",
        """
<!-- PDF_PAGE:120 -->
## PDF p.120
表3-16 silica/SSBR-g-MPL和silica/SSBR-g-MHL复合材料的物理机械性能。
silica/SSBR 452 15.0; silica/SSBR/Si69 406 21.0;
silica/SSBR-g-MPL15 270 15.1; silica/SSBR-g-MPL70 200 14.2;
silica/SSBR-g-MHL33 263 16.4; silica/SSBR-g-MHL114 147 14.2。
羟基官能化使扯断伸长率和拉伸强度呈条件依赖变化。
<!-- PDF_PAGE:123 -->
## PDF p.123
表3-17 羟基官能化SSBR-g-MPL和SSBR-g-MHL的DMTA glass transition temperature (Tg)、0℃ tan delta和60℃ tan delta。
silica/SSBR -9.0 0.472 0.070; silica/SSBR/Si69 -9.2 0.514 0.098;
silica/SSBR-g-MPL15 -8.2 0.831 0.098; silica/SSBR-g-MPL70 -0.90 1.004 0.088;
silica/SSBR-g-MHL33 -4.6 1.112 0.105; silica/SSBR-g-MHL114 0.8 0.959 0.091。
""",
    )
    pool = {"items": [_seed_item()]}
    initial = build_comparison_analysis(
        pool, ["Hydroxyl functionalization", "Epoxy functionalization"]
    )
    recovered, _ = recover_comparison_metric_evidence(
        pool,
        initial,
        batch_root=tmp_path,
    )
    pool["items"].extend(recovered)
    analysis = build_comparison_analysis(
        pool, ["Hydroxyl functionalization", "Epoxy functionalization"]
    )

    by_metric = {row["metric_id"]: row for row in analysis.metric_rows}
    elongation = by_metric["elongation_at_break"]["findings_by_scheme"][HYDROXYL]
    tan_0 = by_metric["tan_delta_0c"]["findings_by_scheme"][HYDROXYL]
    assert elongation["evidence_status"] == "numeric"
    assert tan_0["evidence_status"] == "numeric", [
        (item.page, item.metadata.get("comparison_metrics"), item.metadata.get("comparison_metric_values"))
        for item in recovered
    ]
    assert [value["value"] for value in elongation["values"]] == [
        "270",
        "200",
        "263",
        "147",
    ]
    assert [value["value"] for value in tan_0["values"]] == [
        "0.831",
        "1.004",
        "1.112",
        "0.959",
    ]
    assert all(value["baseline"] for value in tan_0["values"])
    assert all(value["condition"] for value in tan_0["values"])

    rendered = render_comparison_analysis(analysis, locale="zh")
    assert "270 %" in rendered
    assert "1.004 无量纲" in rendered
    assert "DMTA应变0.1%" in rendered

    mechanical_evidence = next(
        item for item in recovered if item.page == "PDF p.120"
    )
    claims = validate_comparison_claims(
        {
            "claims": [
                {
                    "dimension": "mechanical",
                    "claim_type": "scheme_specific_evidence",
                    "scheme_ids": [HYDROXYL],
                    "evidence_ids": [mechanical_evidence.evidence_id],
                    "confidence": "medium",
                    "text_zh": "羟基官能化SSBR-g-MPL15的断裂伸长率为270 %。",
                    "text_en": "Hydroxyl-functionalized SSBR-g-MPL15 has an elongation at break of 270%.",
                    "conditions": "",
                    "limitations": ["same_table_series"],
                }
            ]
        },
        analysis,
        pool,
    )
    assert len(claims) == 1, analysis.validation_issues


def test_recovery_does_not_promote_silica_surface_oh_to_hydroxyl_polymer(
    tmp_path: Path,
) -> None:
    _write_package(
        tmp_path,
        "Thesis-024",
        "<!-- PDF_PAGE:8 -->\n## PDF p.8\n白炭黑表面羟基与硅烷反应，拉伸强度提高。",
    )
    pool = {"items": [_seed_item()]}
    analysis = build_comparison_analysis(
        pool, ["hydroxyl functionalization", "epoxy functionalization"]
    )

    recovered, _ = recover_comparison_metric_evidence(
        pool,
        analysis,
        batch_root=tmp_path,
    )

    assert recovered == []


def test_rich_matrix_cells_show_finding_conditions_grade_and_full_source() -> None:
    hydroxyl = _seed_item()
    hydroxyl.update(
        {
            "evidence_id": "ev-deadbeef",
            "metric_name": "Payne effect",
            "page": "PDF p.125",
            "evidence_text": (
                "羟基官能化SSBR-g-MPL相对未官能化silica/SSBR降低Payne效应，"
                "原因是氢键增强界面作用并改善白炭黑分散。"
            ),
            "control_group": "silica/SSBR",
            "metadata": {
                "document_title": "点击化学法改性丁二烯/苯乙烯聚合物及纳米复合材料的性能研究",
                "author": "高伟",
                "year": 2019,
                "institution": "北京化工大学",
            },
        }
    )
    epoxy = {
        **hydroxyl,
        "evidence_id": "ev-cafebabe",
        "qualified_id": "journal::Journal-001",
        "source_type": "journal",
        "metric_name": "Payne effect",
        "page": "PDF p.8",
        "evidence_text": (
            "Epoxidized SSBR showed a lower Payne effect in a separately reported silica compound."
        ),
        "entity_ids": [EPOXY],
        "metadata": {
            "document_title": "Epoxidized SSBR and silica compounds",
            "author": "Smith J.",
            "year": 2022,
        },
    }
    pool = {"items": [hydroxyl, epoxy]}
    analysis = build_comparison_analysis(
        pool, ["hydroxyl functionalization", "epoxy functionalization"]
    )

    assert analysis.schema_version == "2.0"
    row = next(row for row in analysis.metric_rows if row["metric_id"] == "payne_effect")
    assert row["comparability"] == "mismatched"
    assert row["findings_by_scheme"][HYDROXYL]["direction"] == "decrease"

    rendered = render_comparison_analysis(analysis, locale="zh")
    rendered = render_user_citations(
        rendered,
        pool["items"],
        locale="zh",
        deduplicate_references=False,
        escape_markdown_table=True,
    )
    assert "**结论：**" in rendered
    assert "**机理：**" in rendered
    assert "**条件：**" in rendered
    assert "**证据：**" in rendered
    assert "**来源：**" in rendered
    assert "条件不一致，不能直接排名" in rendered
    assert "点击化学法改性丁二烯/苯乙烯聚合物" in rendered
    assert "第125页" in rendered


def test_recovered_metric_contract_and_sources_are_bilingual_and_language_safe(
    tmp_path: Path,
) -> None:
    _write_package(
        tmp_path,
        "Thesis-024",
        """
<!-- PDF_PAGE:120 -->
## PDF p.120
羟基官能化SSBR-g-MPL复合材料的扯断伸长率和拉伸强度降低。
<!-- PDF_PAGE:122 -->
## PDF p.122
羟基官能化SSBR-g-MPL的DMTA结果表明玻璃化温度升高，0℃ tan S增大，60℃ tan S降低。
<!-- PDF_PAGE:125 -->
## PDF p.125
羟基官能化SSBR-g-MPL的Payne效应先降低，高接枝密度下回升。
""",
    )
    pool = {"items": [_seed_item()]}
    initial = build_comparison_analysis(
        pool, ["羟基官能化", "环氧官能化"]
    )
    recovered, _diagnostics = recover_comparison_metric_evidence(
        pool, initial, batch_root=tmp_path
    )
    pool["items"].extend(recovered)

    zh = build_comparison_analysis(pool, ["羟基官能化", "环氧官能化"])
    en = build_comparison_analysis(
        pool, ["Hydroxyl functionalization", "Epoxy functionalization"]
    )
    assert zh.to_dict() == en.to_dict()

    rendered_en = render_user_citations(
        render_comparison_analysis(en, locale="en"),
        pool["items"],
        locale="en",
        deduplicate_references=False,
        escape_markdown_table=True,
    )
    assert not re.search(r"[\u4e00-\u9fff]", rendered_en)
    assert "Click-chemistry modification of butadiene/styrene polymers" in rendered_en
    assert "Author unavailable in English metadata" in rendered_en
