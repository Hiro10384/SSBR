from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "ssbr-chinese-thesis-synthesis"
    / "scripts"
    / "extract_thesis.py"
)


def _module():
    spec = spec_from_file_location("ssbr_extract_thesis", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_cover_year_ranking_prefers_thesis_date_over_cnki_footer():
    module = _module()

    text = (
        "论文答辩日期 2014c年 04月 22日\n"
        "(C)1994-2022 China Academic Journal Electronic Publishing House"
    )

    assert module.rank_year_candidates(text) == [2014, 2022, 1994]


def test_cover_year_ranking_ignores_year_prefix_inside_student_number():
    module = _module()

    assert module.rank_year_candidates("学号：2010023023") == []


def test_cover_ocr_merge_keeps_text_layer_and_adds_only_missing_lines():
    module = _module()

    merged = module.merge_cover_ocr_text(
        "硕士学位论文\n作者：孙良",
        "硕士学位论文\n作者：孙良\n论文答辩日期：2005年6月17日",
        2005,
    )

    assert merged.count("硕士学位论文") == 1
    assert merged.count("作者：孙良") == 1
    assert "封面 OCR 年份候选：2005" in merged
    assert "论文答辩日期：2005年6月17日" in merged
    assert module.merge_cover_ocr_text(merged, "2005年6月17日", 2005) == merged
