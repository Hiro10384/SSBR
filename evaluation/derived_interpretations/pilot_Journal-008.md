# Journal-008 Derived Interpretation Pilot Evaluation

- Status: **pass**
- Quality score: **100.0 / 100**
- Comparable to or better than current summary for the four specialist domains: **True**
- Model: `qwen3.7-flash-2026-07-15`
- Bundle files: `12`

## Gate Results

| Gate | Result | Evidence |
|---|---|---|
| mechanical: base/zh byte identity | PASS | mechanical.md and mechanical_zh.md |
| mechanical: English contains no CJK | PASS | CJK count=0 |
| mechanical: complete professional structure | PASS | all required sections present |
| dsc: base/zh byte identity | PASS | dsc.md and dsc_zh.md |
| dsc: English contains no CJK | PASS | CJK count=0 |
| dsc: complete professional structure | PASS | all required sections present |
| nmr: base/zh byte identity | PASS | nmr.md and nmr_zh.md |
| nmr: English contains no CJK | PASS | CJK count=0 |
| nmr: complete professional structure | PASS | all required sections present |
| tem: base/zh byte identity | PASS | tem.md and tem_zh.md |
| tem: English contains no CJK | PASS | CJK count=0 |
| tem: complete professional structure | PASS | all required sections present |
| mechanical full table values | PASS | Journal-008 source-specific gate |
| DSC source values without recalculated 1.8 | PASS | Journal-008 source-specific gate |
| NMR Table 6 uses kg/mol and complete Mc values | PASS | Journal-008 source-specific gate |
| TEM is evidence-bounded | PASS | Journal-008 source-specific gate |
| quality comparable to or better than current summary for the four domains | PASS | available_domains=['mechanical', 'dsc', 'nmr', 'tem']; derived_chars=37985; summary_chars=1925; derived_page_locators=99; summary_page_markers=0 |

## Decision

The pilot is approved for batch generation.
