# SSBR database render performance fix

Date: 2026-07-14

## Symptom

- The Chinese and English database pages stayed on the loading state or became unresponsive after the document list arrived.
- An English recommendation page opened in the same browser could also appear slow while a database tab was blocked.

## Evidence and root cause

- Static page, Gradio config, and API responses completed in roughly 30-120 ms.
- A warm `refresh_documents` callback completed in roughly 0.28-0.53 seconds and returned 25 rows from 141 visible documents.
- Before the fix, the database frame appeared first, then the browser renderer stopped responding when Gradio applied the `Dataframe` update containing long literature titles.
- The four-second ingestion timer also updated ten controls even when no ingestion job was selected.

The primary bottleneck was therefore client-side `gr.Dataframe` reconciliation/rendering, not document discovery, the vector store, or the HTTP service. Cold document-index construction and cold web assets were secondary costs.

## Chosen design

Keep the existing backend, filters, paging, document selector, preview, and ingestion workflow. Replace only the read-only `gr.Dataframe` presentation with an escaped, fixed-layout HTML table for the current 25-row page. The existing document dropdown remains the accessible way to open a full summary.

When no ingestion job is active, timer callbacks return `gr.skip()` for all ten outputs. This keeps the timer available for real background jobs without forcing idle UI reconciliation.

The unified PowerShell launcher now treats native stderr warnings as non-fatal. FastAPI's startup deprecation warning previously caused Windows PowerShell to terminate the otherwise healthy server when `$ErrorActionPreference` was `Stop`.

## Safety properties

- Every table header, cell value, tooltip, empty-state string, and region label is HTML-escaped.
- Page size remains 25, bounding browser DOM work.
- Callback output order remains unchanged; only the table payload is converted from a row list to HTML.
- Canonical knowledge-base roots and vector indexes are unchanged.

## Verification plan

1. Compile both database modules.
2. Run focused tests for pagination, renderer escaping, callback output preservation, and idle polling.
3. Restart ports 7861, 7862, and 7870 and verify their pages/configs.
4. Confirm the live configs contain no Dataframe component.
5. Measure cold-ish and warm browser readiness using the first visible `Journal-001` table cell as the completion criterion.
6. Leave the unified English database URL open for the user.

## Measured result

- English database, separate cold-cache origin: 3.334 s to visible data.
- Chinese database, separate cold-cache origin: 3.778 s to visible data.
- English database, warm reload: 1.182 s.
- Chinese database, warm reload: 1.260 s.
- Unified English database URL, warm reload including iframe: 1.052 s.
- English recommendation page, warm reload: 0.640 s.

All measured pages remained responsive after the document list was rendered. The previous post-update browser freeze did not recur.
