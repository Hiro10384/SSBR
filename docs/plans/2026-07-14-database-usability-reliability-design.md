# SSBR Database Usability and Reliability Design

Date: 2026-07-14

## Scope

This change is limited to four database-page defects shared by the Chinese and English shells: opening a document by selecting its table row, committing an accepted ingestion draft, preserving the current page while idle, and enlarging the Document Library refresh button. The recommendation application, retrieval behavior, knowledge-base schema, source documents, and index semantics remain unchanged.

## Considered approaches

1. Restore `gr.Dataframe` and bind its row-select event. This is simple, but it reintroduces the browser reconciliation stall that the 2026-07-14 performance fix removed.
2. Navigate each row through a URL or reload the database frame. This opens documents but loses filters, pagination, and the selected tab.
3. Keep the escaped fixed-layout HTML table and use Gradio HTML's custom event bridge. Each rendered row carries an escaped document key, supports click plus Enter/Space, and sends only that key to the existing preview callback. This is the selected approach because it preserves the bounded 25-row DOM and existing dropdown fallback.

## Data and state flow

The renderer obtains row keys from the same dropdown-choice update returned by `refresh_documents`, so the visible row and opened document cannot diverge. The upload service already stores the original PDF in durable upload storage; before canonical commit it will restore `source.pdf` into the draft source directory if the summarizer omitted it. Existing accepted drafts are therefore repaired as well as new ones, while hash validation, Markdown validation, duplicate checks, canonical locking, and index refresh stay intact.

The four-second page-wide timer is removed because every tick can reconcile ten controls and reset the selected tab. Background ingestion itself remains unchanged, and the existing explicit Refresh Job Status control continues to load queued, running, and terminal states on demand. The refresh-button change is isolated through one element class and bilingual label-independent CSS.

## Verification

Focused tests cover escaped row keys and custom-event preview, keyboard-capable row markup, PDF restoration from stable storage, terminal poll skips, bilingual shared routing, and the refresh-button contract. Existing ingestion, database, canonical, and full suites are then run before live Chinese and English service checks.
