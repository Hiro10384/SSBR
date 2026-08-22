from __future__ import annotations

from scripts.repair_thesis_cover_metadata import merge_cover_pages, patch_summary


CORRECTION = {
    "year": 2010,
    "institution_zh": "青岛科技大学",
    "institution_en": "Qingdao University of Science and Technology",
    "degree_major_zh": "硕士 / 材料学",
    "degree_major_en": "Master / Materials Science",
    "advisor_zh": "赵树高",
    "advisor_en": "Zhao Shugao",
}


def test_patch_summary_updates_chinese_cover_metadata_only() -> None:
    source = """---
year: null
---
| 学校 | 未可靠提取 |
| 学位/专业 | 未可靠提取 / 未可靠提取 |
| 导师 | 未可靠提取 |
| 年份 | 未可靠提取 |
| 元数据 | incomplete | 缺失学校、年份、导师姓名、学位级别 |

正文中的“未可靠提取”必须保留。
"""
    result = patch_summary(source, CORRECTION, locale="zh")
    assert "year: 2010" in result
    assert "| 学校 | 青岛科技大学 |" in result
    assert "| 学位/专业 | 硕士 / 材料学 |" in result
    assert "| 导师 | 赵树高 |" in result
    assert "| 年份 | 2010 |" in result
    assert "正文中的“未可靠提取”必须保留。" in result


def test_patch_summary_accepts_spaced_english_degree_label() -> None:
    source = """---
year: null
---
| Institution | Not reliably extracted |
| Degree / Major | Not reliably extracted |
| Advisor | Not reliably extracted |
| Year | Not reliably extracted |
| Metadata | partial | Year missing. |
"""
    result = patch_summary(source, CORRECTION, locale="en")
    assert "year: 2010" in result
    assert "| Institution | Qingdao University of Science and Technology |" in result
    assert "| Degree / Major | Master / Materials Science |" in result
    assert "| Advisor | Zhao Shugao |" in result
    assert "| Year | 2010 |" in result


def test_merge_cover_pages_leaves_body_pages_byte_equivalent() -> None:
    source = """<!-- PDF_PAGE:1 -->

## PDF p.1

[本页无可提取文本，内容见原 PDF。]

<!-- PDF_PAGE:2 -->

## PDF p.2

正文内容不能变化。
"""
    result = merge_cover_pages(
        source,
        {1: "[封面 OCR 补充文本，仅用于元数据复核]\n2010年06月08日"},
    )
    assert "2010年06月08日" in result
    assert "正文内容不能变化。" in result
    assert result.count("<!-- PDF_PAGE:") == 2
