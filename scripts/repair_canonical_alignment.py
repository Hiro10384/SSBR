"""Repair the confirmed 2026-07-17 canonical package alignment defects.

This is intentionally a narrow, manifest-driven repair.  It refuses unexpected
source hashes, takes a package backup before mutation, regenerates page-addressed
text from the verified PDF, and can synchronize the PostgreSQL registry after a
successful index rebuild.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

import fitz
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.canonical_package_audit import _clean_doi, _extract_dois, _title_similarity
from scripts.library_migration import _extract_pdf_package


BATCH_ID = "20260713_three_library_v2"
# This one-off repair is deliberately locked to the retired batch above.  Its
# directory names describe that historical on-disk layout and must not be used
# as the active library contract for later releases.
LEGACY_REPAIR_LIBRARY_DIRS = ("journal", "cn_thesis", "en_thesis")
SOURCE_REPAIRS: dict[str, dict[str, str]] = {
    "Journal-003": {
        "path": "../SSBR文献/3999/j.polymer.2010.03.006.pdf.pdf",
        "sha256": "7a3d1d8e425e0fc175249aed3cb687dab664d9e44f1fe0a5e5acad4ec0842511",
        "doi": "10.1016/j.polymer.2010.03.006",
        "title": "Study on the structure and properties of SSBR with large-volume functional groups at the end of chains",
    },
    "Journal-017": {
        "path": "../SSBR文献/3683/fchem.2018.00240.pdf.pdf",
        "sha256": "b029f86270d9d92921ec6ba6c301eb18e7c83f0b9f06412863c6a49f3f7cd6a1",
        "doi": "10.3389/fchem.2018.00240",
        "title": "Novel Design of Eco-Friendly Super Elastomer Materials With Optimized Hard Segments Micro-Structure: Toward Next-Generation High-Performance Tires",
    },
    "Journal-018": {
        "path": "../SSBR文献/3682/j.nanoen.2018.03.038.pdf.pdf",
        "sha256": "69de0511fd24421855fe3f0e78ad444badf0d5ff811bf2869537371a215254d9",
        "doi": "10.1016/j.nanoen.2018.03.038",
        "title": "Rational Design of Advanced Elastomer Nanocomposites Towards Extremely Energy-saving Tires Based on Macromolecular Assembly Strategy",
    },
    "Journal-019": {
        "path": "literature/10.1016_j.polymer.2018.04.039_Zhang_2018.pdf",
        "sha256": "1c661a8c700a625053d9b1e47bd64cd8e92ca3afa907a0a2821bf40a6b3518ea",
        "doi": "10.1016/j.polymer.2018.04.039",
        "title": "Regulation of mechanical properties of diene rubber cured by oxa-Michael Reaction via manipulating network structure",
    },
    "Journal-022": {
        "path": "literature/10.1039_c9ra02783a_Gao_2019.pdf",
        "sha256": "10aa7c17ec469c978c536f247a81c31badd353ed8cfc51bfe341a8ff514292dc",
        "doi": "10.1039/c9ra02783a",
        "title": "Interfacial interaction modes construction of various functional SSBR–silica towards high filler dispersion and excellent composites performances",
    },
    "Journal-054": {
        "path": "../SSBR文献/4127/Hui 等 - 2023 - Silane coupling agent 3-aminopropyltriethoxysilane modified silicaepoxidized solution-polymerized s.pdf",
        "sha256": "e4d60a1c5ae7a2bd848ee7f4eefb3b2f5df69511e7730d3b23db8d79bfdde644",
        "doi": "10.1002/pc.27610",
        "title": "Silane coupling agent 3-aminopropyltriethoxysilane modified silica/epoxidized solution-polymerized styrene butadiene rubber nanocomposites",
    },
}

RECORD_PATCHES: dict[str, dict[str, Any]] = {
    "Journal-034": {"doi": "10.1002/marc.202100692"},
    "Journal-040": {"doi": "10.1021/acs.iecr.1c03702"},
    "Journal-047": {"doi": "10.1016/j.polymer.2025.128729"},
    "Journal-048": {
        "doi": "10.1016/j.reactfunctpolym.2025.106258",
        "source_path": "literature/10.1016_j.reactfunctpolym.2025.106258_Li_2025.pdf",
    },
    "Journal-049": {"doi": "10.1016/j.eurpolymj.2024.113653"},
    "Journal-054": {
        "title": "Silane coupling agent 3-aminopropyltriethoxysilane modified silica/epoxidized solution-polymerized styrene butadiene rubber nanocomposites",
        "title_en": "Silane coupling agent 3-aminopropyltriethoxysilane modified silica/epoxidized solution-polymerized styrene butadiene rubber nanocomposites",
        "author": "Jiong Hui; Ling Liu; Zhexu Yu; Qifei Wu; Liqun Zhang",
        "year": 2023,
        "journal_name": "Polymer Composites",
        "doi": "10.1002/pc.27610",
        "language": "en",
    },
}

OLD_DOIS = {
    "Journal-034": "10.1002/marc.202200366",
    "Journal-040": "10.1021/acs.iecr.1c04519",
    "Journal-047": "10.1016/j.polymer.2024.128729",
    "Journal-048": "10.1016/j.reactfunctpolym.2024.106258",
    "Journal-049": "10.1016/j.europolj.2024.113653",
}

SUMMARY_METADATA_IDS = {f"Journal-{number:03d}" for number in range(52, 65)}
SUMMARY_METADATA_IDS.update(OLD_DOIS)
SUMMARY_METADATA_IDS.update({"Journal-019", "Journal-054"})

ZH_TITLES = {
    "Journal-054": "硅烷偶联剂3-氨丙基三乙氧基硅烷改性白炭黑/环氧化溶聚丁苯橡胶纳米复合材料",
}

JOURNAL_019_EN = """# Regulation of Mechanical Properties of Diene Rubber Cured by Oxa-Michael Reaction via Manipulating Network Structure

## One-Sentence Summary

Hydroxyl-functionalized SSBR was prepared by thiol-ene modification and cured with multifunctional acrylates through an additive-free oxa-Michael reaction; curing temperature, hydroxyl content, acrylate content, and acrylate functionality provide direct control over network structure and mechanical performance.

## Publication Information

| Field | Value |
|---|---|
| Database ID | Journal-019 |
| Authors | Xuhui Zhang, Zhenghai Tang, and Baochun Guo |
| Journal | Polymer 144 (2018) 57-64 |
| DOI | 10.1016/j.polymer.2018.04.039 |

## Materials and Method

Pendant hydroxyl groups were introduced onto solution-polymerized styrene-butadiene rubber by a thiol-ene click reaction. The modified SSBR was then crosslinked with acrylates of different functionality through the oxa-Michael reaction without conventional sulfur-curing additives, activators, accelerators, or antioxidants.

## Main Findings

- Increasing SSBR hydroxyl content increased tensile strength and modulus while leaving break strain approximately unchanged.
- Increasing acrylate content and functionality raised crosslink density and improved mechanical properties, with the most pronounced effect on modulus.
- For the compared formulations, raising crosslinker functionality increased maximum cure torque from 8.2 to 11.6 N·m; the high-functionality formulation showed about 90% higher 200% tensile modulus and 51% higher tensile strength than the low-functionality formulation.
- Mooney-Rivlin analysis linked the performance changes to more strong crosslinks, fewer weak constraints, and stronger strain hardening.

## Scope and Limitations

The paper establishes a green curing route and a network-property relationship for hydroxylated SSBR. It does not study silica dispersion or claim compound-level tire performance; those questions require separate filler and tread-formulation evidence.

## Evidence Traceability

- PDF p. 1: title, authors, DOI, abstract, and study scope.
- PDF pp. 2-6: SSBR hydroxylation, oxa-Michael curing design, and effects of curing variables.
- PDF pp. 7-8: functionality comparison, Mooney-Rivlin analysis, quantitative improvements, and conclusion.

The page-addressable source is preserved in `full_text.md`, and the verified article is preserved as `source.pdf`.

## Identifier History

- **Current canonical ID:** Journal-019
- **Legacy aliases (lookup only):** SSBR-017, SSBR-058
"""

JOURNAL_052_ZH = """# 结合分子动力学模拟与机器学习技术预测聚合物玻璃化转变温度

## 一句话总结

该研究以 SSBR 中苯乙烯、1,2-丁二烯、顺式-1,4-丁二烯和反式-1,4-丁二烯四类结构单元的比例为输入，结合全原子分子动力学、最近邻插值、普通克里金和 XGBoost，在小样本条件下建立了高精度玻璃化转变温度（Tg）预测流程。

## 文献信息

| 字段 | 内容 |
|---|---|
| 文档 ID | Journal-052 |
| 期刊 | Materials Today Communications 40 (2024) 110181 |
| 作者 | Siqi Zhan、Wanhui Huang、Caibo Dong、Qionghai Chen、Hengheng Zhao、Pengwei Duan、Anwen Hu、Qian Li、Ying Li、Jun Liu、Liqun Zhang |
| DOI | 10.1016/j.mtcomm.2024.110181 |

## 研究设计

作者构建了 40 个全原子 SSBR 体系，每个体系包含 10 条、每条 60 个重复单元的聚合物链，并通过温度-体积关系获得 Tg。为缓解原始样本量有限的问题，研究先以最近邻插值生成候选点，再用普通克里金重新赋予 Tg 标签，形成约 800 个样本；随后比较 XGBoost、岭回归、LASSO 和支持向量回归。

## 主要结果

- XGBoost 的测试集决定系数 R² 为 0.9710，RMSE 为 0.736，优于其余三类模型。
- 支持向量回归的测试集 R² 为 0.9651、RMSE 为 1.057；两种线性模型的测试集 R² 约为 0.845。
- 900 次重复 XGBoost 实验的 R² 范围为 0.9432-0.9825，平均约 0.9703。
- 对 4 组未参与训练的新组成，机器学习结果与新增全原子模拟结果接近，同时显著降低了计算成本。

## 适用边界

该模型回答的是 SSBR 微观组成与 Tg 的关系，不直接评价白炭黑分散、偶联反应、混炼过程或成品胎面滚阻/湿抓地。超出原始 40 个体系覆盖范围的外推仍需新的模拟或实验验证。

## 证据定位

- PDF 第 1 页：题名、作者、DOI、摘要和主要结果。
- PDF 第 2-3 页：结构单元、40 个体系及分子动力学流程。
- PDF 第 4-6 页：NNI-OK 数据扩充、PCA 与聚类。
- PDF 第 7-9 页：模型对比、900 次重复检验和 4 组新组成验证。

逐页全文见 `full_text.md`，原始论文见 `source.pdf`。

## 编号沿革

- **当前规范编号：** Journal-052
- **旧编号（仅用于兼容检索）：** SSBR-203
"""

JOURNAL_054_ZH = """# 硅烷偶联剂3-氨丙基三乙氧基硅烷改性白炭黑/环氧化溶聚丁苯橡胶纳米复合材料

## 一句话总结

该研究在环氧化溶聚丁苯橡胶（ESSBR）/白炭黑体系中少量引入 3-氨丙基三乙氧基硅烷（APTES），利用环氧基、氨基、乙氧基与白炭黑表面羟基之间的反应协同改善分散和交联网络，并比较了两种 APTES 加入顺序。

## 文献信息

| 字段 | 内容 |
|---|---|
| 文档 ID | Journal-054 |
| 作者 | Jiong Hui、Ling Liu、Zhexu Yu、Qifei Wu、Liqun Zhang |
| 期刊 | Polymer Composites 44 (2023) 6957-6968 |
| DOI | 10.1002/pc.27610 |

## 体系与机理

研究使用环氧化程度约 9% 的 ESSBR，比较 ESSBR/APTES/白炭黑、ESSBR/白炭黑/APTES、未加 APTES 的 ESSBR/白炭黑，以及 SSBR/TESPD/白炭黑对照体系。APTES 的乙氧基可与白炭黑表面羟基发生硅烷化，氨基可与 ESSBR 环氧基反应；ESSBR 环氧基也可与白炭黑表面发生界面反应，从而同时调节填料分散和交联密度。

## 主要结果

- 先让 ESSBR 与 APTES 作用再加入白炭黑的路线获得了最佳白炭黑分散和更强界面作用。
- 与 SSBR/TESPD/白炭黑相比，ESSBR/APTES/白炭黑的湿滑阻力指标提高 133%，滚动阻力指标降低 14%。
- 该路线使用更少的硅烷偶联剂，并降低硅烷化相关挥发性有机物排放。
- APTES 的加入顺序会影响其与 ESSBR 环氧基和白炭黑羟基的竞争反应，因此两种路线的分散与交联效果不同。

## 适用边界

结论针对本文 ESSBR 环氧化程度、白炭黑和配方条件；133% 与 14% 为相对于文中 TESPD 对照体系的指标变化，不能脱离配方直接外推到其他胎面体系。

## 证据定位

- PDF 第 1-2 页：题名、作者、DOI、摘要、反应设想与材料。
- PDF 第 3-8 页：加工、交联、TEM 分散、动态与力学性能。
- PDF 第 9-10 页：tan δ、耐磨结果与结论。

逐页全文见 `full_text.md`，原始论文见 `source.pdf`。

## 编号沿革

- **当前规范编号：** Journal-054
"""

JOURNAL_054_EN = """# Silane Coupling Agent 3-Aminopropyltriethoxysilane Modified Silica/Epoxidized Solution-Polymerized Styrene Butadiene Rubber Nanocomposites

## One-Sentence Summary

A small amount of 3-aminopropyltriethoxysilane (APTES) was used in epoxidized SSBR/silica compounds to coordinate silica dispersion and crosslink density through reactions among epoxy, amino, ethoxy, and silica-silanol groups, with the APTES addition sequence determining the final network.

## Publication Information

| Field | Value |
|---|---|
| Database ID | Journal-054 |
| Authors | Jiong Hui, Ling Liu, Zhexu Yu, Qifei Wu, and Liqun Zhang |
| Journal | Polymer Composites 44 (2023) 6957-6968 |
| DOI | 10.1002/pc.27610 |

## Materials and Mechanism

The study used ESSBR with an epoxidation degree of approximately 9% and compared ESSBR/APTES/silica, ESSBR/silica/APTES, ESSBR/silica without APTES, and an SSBR/TESPD/silica reference. APTES ethoxy groups can react with silica silanols, its amino group can react with ESSBR epoxy groups, and ESSBR epoxy groups can also contribute to the silica interface. These competing reactions link filler dispersion to crosslink-network development.

## Main Findings

- Adding APTES to ESSBR before silica produced the best silica dispersion and interfacial interaction among the tested sequences.
- Relative to the SSBR/TESPD/silica reference, ESSBR/APTES/silica showed a 133% improvement in the wet-skid indicator and a 14% reduction in the rolling-resistance indicator.
- The proposed route required less silane coupling agent and reduced silanization-related volatile-organic-compound emissions.
- Adding APTES after ESSBR/silica led to a different balance of hydrogen bonding and covalent reactions and therefore inferior dispersion to the preferred sequence.

## Scope and Limitations

The quantitative gains are formulation-specific comparisons against the paper's TESPD reference. They should not be transferred to other ESSBR epoxidation levels, silica grades, or tire formulations without validation.

## Evidence Traceability

- PDF pp. 1-2: title, authors, DOI, abstract, reaction concept, and materials.
- PDF pp. 3-8: processing, network analysis, TEM dispersion, dynamic, and mechanical results.
- PDF pp. 9-10: tan-delta, abrasion results, and conclusion.

The page-addressable source is preserved in `full_text.md`, and the verified article is preserved as `source.pdf`.

## Identifier History

- **Current canonical ID:** Journal-054
"""

BODY_REPLACEMENTS = {
    ("Journal-019", "summary_en.md"): JOURNAL_019_EN,
    ("Journal-052", "summary_zh.md"): JOURNAL_052_ZH,
    ("Journal-054", "summary_zh.md"): JOURNAL_054_ZH,
    ("Journal-054", "summary_en.md"): JOURNAL_054_EN,
}

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.DOTALL)


def _sha256(path: Path, block_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(block_size):
            digest.update(block)
    return digest.hexdigest()


def _atomic_text(path: Path, content: str) -> None:
    temporary = path.with_name(f".{path.name}.repairing")
    temporary.write_text(content, encoding="utf-8")
    os.replace(temporary, path)


def _atomic_json(path: Path, value: Any) -> None:
    _atomic_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def _resolve_project_path(value: str) -> Path:
    path = (PROJECT_ROOT / value).resolve()
    if PROJECT_ROOT not in path.parents:
        raise ValueError(f"Repair source escaped the project root: {path}")
    return path


def _resolve_source_path(value: str) -> Path:
    path = (PROJECT_ROOT / value).resolve()
    if PROJECT_ROOT in path.parents:
        return path
    literature_root = (PROJECT_ROOT.parent / "SSBR文献").resolve()
    if path == literature_root or literature_root in path.parents:
        return path
    raise ValueError(f"Repair source escaped the approved literature roots: {path}")


def _summary_parts(path: Path) -> tuple[dict[str, Any], str]:
    content = path.read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(content)
    if not match:
        raise ValueError(f"Summary has no YAML front matter: {path}")
    metadata = yaml.safe_load(match.group(1)) or {}
    if not isinstance(metadata, dict):
        raise ValueError(f"Summary front matter is not a mapping: {path}")
    return metadata, match.group(2)


def _summary_content(metadata: dict[str, Any], body: str) -> str:
    front = yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False, width=1000)
    return f"---\n{front}---\n{body.strip()}\n"


def _validate_source(visible_id: str, specification: dict[str, str]) -> Path:
    source = _resolve_source_path(specification["path"])
    if not source.is_file():
        raise FileNotFoundError(source)
    actual_hash = _sha256(source)
    if actual_hash != specification["sha256"]:
        raise RuntimeError(f"{visible_id}: source hash changed: {actual_hash}")
    document = fitz.open(source)
    try:
        metadata = dict(document.metadata or {})
        first_pages = "\n".join(
            document[index].get_text("text") for index in range(min(2, document.page_count))
        )
    finally:
        document.close()
    title_score = _title_similarity(specification["title"], metadata.get("title"))
    if title_score < 0.70:
        raise RuntimeError(f"{visible_id}: candidate PDF title score is only {title_score:.3f}")
    dois = _extract_dois("\n".join(str(value or "") for value in metadata.values()) + first_pages)
    if _clean_doi(specification["doi"]) not in dois:
        raise RuntimeError(f"{visible_id}: candidate PDF does not expose DOI {specification['doi']}")
    return source


def _summary_asset(relative_path: str, path: Path) -> dict[str, Any]:
    locale = "en" if relative_path == "summary_en.md" else "zh"
    return {
        "asset_type": "text",
        "relative_path": relative_path,
        "source_sha256": _sha256(path),
        "page_number": None,
        "caption": f"Canonical summary ({relative_path})",
        "quality_status": "accepted",
        "metadata": {"locale": locale, "size_bytes": path.stat().st_size},
    }


def _synchronize_assets(
    record: dict[str, Any],
    package_dir: Path,
    extraction_assets: list[dict[str, Any]] | None,
) -> None:
    summary_names = ("summary.md", "summary_zh.md", "summary_en.md")
    if extraction_assets is None:
        retained = [
            copy.deepcopy(asset)
            for asset in record.get("assets") or []
            if str(asset.get("relative_path") or "") not in summary_names
        ]
    else:
        retained = copy.deepcopy(extraction_assets)
    retained.extend(_summary_asset(name, package_dir / name) for name in summary_names)
    record["assets"] = retained


def _rewrite_summaries(visible_id: str, record: dict[str, Any], package_dir: Path) -> None:
    aliases = copy.deepcopy(record.get("aliases") or [])
    rendered: dict[str, str] = {}
    for name in ("summary_zh.md", "summary_en.md"):
        path = package_dir / name
        metadata, body = _summary_parts(path)
        if (visible_id, name) in BODY_REPLACEMENTS:
            body = BODY_REPLACEMENTS[(visible_id, name)]
        old_doi = OLD_DOIS.get(visible_id)
        if old_doi:
            body = re.sub(re.escape(old_doi), str(record.get("doi") or ""), body, flags=re.IGNORECASE)
        metadata.update(
            {
                "internal_id": record["internal_id"],
                "visible_id": record["visible_id"],
                "library": record["library"],
                "document_type": record["document_type"],
                "language": record.get("language") or "unknown",
                "author": record.get("author") or None,
                "year": record.get("year"),
                "doi": record.get("doi") or None,
                "aliases": aliases,
                "quality_status": record["quality_status"],
                "migration_batch_id": record["migration_batch_id"],
            }
        )
        if name == "summary_en.md":
            metadata["title"] = record.get("title_en") or record["title"]
        elif visible_id in ZH_TITLES:
            metadata["title"] = ZH_TITLES[visible_id]
        rendered[name] = _summary_content(metadata, body)
        _atomic_text(path, rendered[name])
    _atomic_text(package_dir / "summary.md", rendered["summary_zh.md"])


def _replace_source(
    visible_id: str,
    record: dict[str, Any],
    package_dir: Path,
    source: Path,
) -> list[dict[str, Any]]:
    temporary = Path(tempfile.mkdtemp(prefix=f".{visible_id}.repair-", dir=package_dir.parent))
    try:
        extraction = _extract_pdf_package(source, temporary)
        if not (extraction.get("text_quality") or {}).get("acceptable"):
            raise RuntimeError(f"{visible_id}: regenerated text did not pass the quality gate")
        old_assets = package_dir / "assets"
        if old_assets.exists():
            resolved = old_assets.resolve()
            if package_dir.resolve() not in resolved.parents:
                raise RuntimeError(f"Unsafe asset path: {resolved}")
            shutil.rmtree(resolved)
        for name in ("source.pdf", "full_text.md"):
            os.replace(temporary / name, package_dir / name)
        if (temporary / "assets").exists():
            os.replace(temporary / "assets", package_dir / "assets")
        record["source_path"] = str(source)
        record["source_sha256"] = extraction["source_sha256"]
        record["extraction"] = {key: value for key, value in extraction.items() if key != "assets"}
        return list(extraction["assets"])
    finally:
        shutil.rmtree(temporary, ignore_errors=True)


def _prepare_curated_source_copy(batch_root: Path, apply: bool) -> None:
    record = json.loads((batch_root / "journal" / "Journal-048" / "record.json").read_text(encoding="utf-8"))
    source = batch_root / "journal" / "Journal-048" / "source.pdf"
    if _sha256(source) != record["source_sha256"]:
        raise RuntimeError("Journal-048 canonical PDF hash changed before provenance repair")
    target = _resolve_project_path(RECORD_PATCHES["Journal-048"]["source_path"])
    if target.exists() and _sha256(target) != _sha256(source):
        raise RuntimeError(f"Journal-048 curated target already exists with different bytes: {target}")
    if apply and not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)


def repair_batch(batch_root: str | Path, backup_root: str | Path, *, apply: bool) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    backup = Path(backup_root).resolve()
    if root.name != BATCH_ID or root.parent.name != ".staging":
        raise ValueError(f"Refusing unexpected batch root: {root}")
    affected = sorted(set(SOURCE_REPAIRS) | set(RECORD_PATCHES) | SUMMARY_METADATA_IDS)
    sources = {visible_id: _validate_source(visible_id, spec) for visible_id, spec in SOURCE_REPAIRS.items()}
    _prepare_curated_source_copy(root, apply=False)
    if not apply:
        return {
            "mode": "dry-run",
            "batch_root": str(root),
            "affected_visible_ids": affected,
            "source_repairs": sorted(SOURCE_REPAIRS),
            "record_patches": sorted(RECORD_PATCHES),
            "summary_repairs": sorted(SUMMARY_METADATA_IDS),
            "validated_source_hashes": {key: _sha256(path) for key, path in sources.items()},
        }
    if backup.exists():
        raise FileExistsError(f"Backup target must not exist: {backup}")
    backup.mkdir(parents=True)
    (backup / "journal").mkdir()
    shutil.copy2(root / "manifest.json", backup / "manifest.json")
    for visible_id in affected:
        package_dir = root / "journal" / visible_id
        if not package_dir.is_dir():
            raise FileNotFoundError(package_dir)
        shutil.copytree(package_dir, backup / "journal" / visible_id)
    _prepare_curated_source_copy(root, apply=True)

    for visible_id in affected:
        package_dir = root / "journal" / visible_id
        record_path = package_dir / "record.json"
        record = json.loads(record_path.read_text(encoding="utf-8"))
        extraction_assets = None
        if visible_id in SOURCE_REPAIRS:
            extraction_assets = _replace_source(
                visible_id, record, package_dir, sources[visible_id]
            )
        if visible_id in RECORD_PATCHES:
            patch = copy.deepcopy(RECORD_PATCHES[visible_id])
            if "source_path" in patch:
                patch["source_path"] = str(_resolve_project_path(patch["source_path"]))
            record.update(patch)
        if visible_id in SUMMARY_METADATA_IDS:
            _rewrite_summaries(visible_id, record, package_dir)
        _synchronize_assets(record, package_dir, extraction_assets)
        _atomic_json(record_path, record)

    repair_manifest = {
        "schema_version": 1,
        "repair_id": "canonical-alignment-20260717",
        "batch_id": BATCH_ID,
        "affected_visible_ids": affected,
        "source_repairs": SOURCE_REPAIRS,
        "record_patches": RECORD_PATCHES,
        "backup_root": str(backup),
    }
    _atomic_json(backup / "repair_manifest.json", repair_manifest)
    return {
        "mode": "applied",
        "batch_root": str(root),
        "backup_root": str(backup),
        "affected_visible_ids": affected,
        "source_repair_count": len(SOURCE_REPAIRS),
        "record_patch_count": len(RECORD_PATCHES),
        "summary_repair_count": len(SUMMARY_METADATA_IDS),
    }


def sync_registry(batch_root: str | Path, database_url: str) -> dict[str, Any]:
    from sqlalchemy import delete, func, select
    from sqlalchemy.orm import Session

    from scripts.ingestion_db import (
        DocumentAlias,
        DocumentAsset,
        DocumentEvidence,
        DocumentRecord,
        MigrationBatch,
        create_db_engine,
    )
    from scripts.library_registry import _asset_id, validate_registry_batch

    root = Path(batch_root).resolve()
    records = []
    for library in LEGACY_REPAIR_LIBRARY_DIRS:
        for path in sorted((root / library).glob("*/record.json")):
            record = json.loads(path.read_text(encoding="utf-8"))
            records.append(record)
    for path in sorted((root / "quarantine").glob("*/record.json")):
        records.append(json.loads(path.read_text(encoding="utf-8")))
    evidence_path = root / "indexes" / "evidence_records.jsonl"
    evidence_rows = [
        json.loads(line)
        for line in evidence_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    engine = create_db_engine(database_url)
    with Session(engine) as session:
        batch = session.get(MigrationBatch, BATCH_ID)
        if batch is None or not batch.is_active:
            raise RuntimeError(f"Active registry batch not found: {BATCH_ID}")
        db_records = {
            row.internal_id: row
            for row in session.scalars(
                select(DocumentRecord).where(DocumentRecord.migration_batch_id == BATCH_ID)
            )
        }
        if set(db_records) != {row["internal_id"] for row in records}:
            raise RuntimeError("Filesystem and registry document identities differ")
        document_ids = list(db_records)
        session.execute(delete(DocumentEvidence).where(DocumentEvidence.internal_id.in_(document_ids)))
        session.execute(delete(DocumentAsset).where(DocumentAsset.internal_id.in_(document_ids)))
        for record in records:
            target = db_records[record["internal_id"]]
            for field in (
                "visible_id", "library", "document_type", "language", "title", "title_en",
                "author", "year", "institution", "journal_name", "doi", "source_sha256",
                "source_path", "package_path", "quality_status", "quality_score",
            ):
                setattr(target, field, record.get(field))
            target.metadata_json = {
                "schema_version": record.get("schema_version", 1),
                "package_relative_path": record.get("package_relative_path", ""),
                "quality_failures_before_remediation": record.get(
                    "quality_failures_before_remediation", []
                ),
                "extraction": record.get("extraction", {}),
                "revision_type": "canonical_alignment_repair_20260717",
            }
            for asset in record.get("assets") or []:
                session.add(
                    DocumentAsset(
                        asset_id=_asset_id(record["internal_id"], asset["relative_path"]),
                        internal_id=record["internal_id"],
                        asset_type=asset["asset_type"],
                        relative_path=asset["relative_path"],
                        source_sha256=asset["source_sha256"],
                        page_number=asset.get("page_number"),
                        caption=asset.get("caption") or "",
                        quality_status=asset.get("quality_status") or "accepted",
                        metadata_json=asset.get("metadata") or {},
                    )
                )
        for evidence in evidence_rows:
            session.add(
                DocumentEvidence(
                    evidence_id=evidence["evidence_id"],
                    internal_id=evidence["internal_id"],
                    chunk_id=evidence["chunk_id"],
                    page_number=evidence.get("page_number"),
                    section=evidence.get("section") or "",
                    chunk_sequence=int(evidence.get("chunk_sequence") or 0),
                    source_locator=evidence["source_locator"],
                    content_sha256=evidence["content_sha256"],
                    metadata_json=evidence.get("metadata") or {},
                )
            )
        alias_count = session.scalar(
            select(func.count())
            .select_from(DocumentAlias)
            .join(DocumentRecord, DocumentAlias.internal_id == DocumentRecord.internal_id)
            .where(DocumentRecord.migration_batch_id == BATCH_ID)
        ) or 0
        batch.statistics_json = {
            "documents": len(records),
            "accepted": sum(record.get("quality_status") == "accepted" for record in records),
            "aliases": int(alias_count),
            "assets": sum(len(record.get("assets") or []) for record in records),
            "evidence": len(evidence_rows),
            "last_revision": "canonical_alignment_repair_20260717",
        }
        session.commit()
        validation = validate_registry_batch(session, BATCH_ID, check_files=False)
    return {"registry_synchronized": True, **validation}


def activate_vector_path(batch_root: str | Path, vector_path: str | Path) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    vector = Path(vector_path).resolve()
    if not vector.is_dir() or not (vector / "chroma.sqlite3").is_file():
        raise FileNotFoundError(f"Cold vector store is incomplete: {vector}")
    pointer_path = PROJECT_ROOT / "knowledge_base" / "active_batch.json"
    pointer = json.loads(pointer_path.read_text(encoding="utf-8"))
    if pointer.get("batch_id") != BATCH_ID or Path(pointer.get("root") or "").resolve() != root:
        raise RuntimeError("Active pointer does not identify the repaired batch")
    pointer["chroma_runtime_path"] = str(vector)
    _atomic_json(pointer_path, pointer)
    return {"active_batch": BATCH_ID, "chroma_runtime_path": str(vector)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    repair = subparsers.add_parser("repair")
    repair.add_argument("--batch-root", required=True)
    repair.add_argument("--backup-root", required=True)
    repair.add_argument("--apply", action="store_true")
    registry = subparsers.add_parser("sync-registry")
    registry.add_argument("--batch-root", required=True)
    registry.add_argument("--database-url", required=True)
    activate = subparsers.add_parser("activate-vector")
    activate.add_argument("--batch-root", required=True)
    activate.add_argument("--vector-path", required=True)
    args = parser.parse_args(argv)
    if args.command == "repair":
        result = repair_batch(args.batch_root, args.backup_root, apply=args.apply)
    elif args.command == "sync-registry":
        result = sync_registry(args.batch_root, args.database_url)
    else:
        result = activate_vector_path(args.batch_root, args.vector_path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
