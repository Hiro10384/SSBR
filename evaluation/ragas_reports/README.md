# RAGAS Reports

Only reports that explicitly include `报告状态: VALID` or `Report status: VALID`
should be used as official quality evidence.

The current official dataset is
`2026-08-06.current-three-library.v1`. It is a strict Chinese/English paired set
for the active Journal + Thesis + Patent corpus. Current reports must record the
dataset version, language, active batch, index generation, and all three source
counts.

Legacy reports in this directory may predate the fail-fast evaluator checks. In
particular, reports that contain API error text as answers, zero response time,
no retrieved samples, stale two-library sample IDs, or rule-based fallback scores
are invalid even if some metric columns contain numeric values.

Use `scripts/evaluation/ragas_evaluator.py --mode current --language zh|en` for
current RAGAS runs. The matching system benchmark remains at the historical path
`scripts/evaluation/dual_kb_performance.py`, but now measures all three current
libraries. See `docs/ragas-evaluation-guide.md` for commands and acceptance rules.
