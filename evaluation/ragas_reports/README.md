# RAGAS Reports

Only reports that explicitly include `Report Status: VALID` should be used as
official quality evidence.

Legacy reports in this directory may predate the fail-fast evaluator checks. A
report is invalid if it contains API error text as answers, zero response time,
empty retrieved contexts, or substitute scores that are not clearly labeled.
