# SSBR Database Browser Performance Optimization

## Objective

Remove the database-page stalls caused by rescanning every Markdown summary, returning every record to Gradio, and rendering a full document during initial load. Preserve bilingual UI behavior, body-text search, source filters, row/dropdown preview, and ingestion refresh semantics without rebuilding vector indexes or changing literature content.

## Implemented architecture

- `scripts/kb_database.py` now keeps an immutable per-source document index guarded by an `RLock`.
- Cache fingerprints include each `summary.md` path, nanosecond modification time, and size. Added, changed, and deleted files automatically invalidate only the affected source.
- Concurrent cold callers publish one complete source index and never observe a partially built cache.
- The database UI returns 25 records per page, clamps invalid page numbers, resets filters/searches to page one, and exposes Previous/Next controls.
- Initial refresh returns a selection prompt rather than reading and rendering the first full summary.
- Explicit Refresh clears the relevant cache; successful ingestion commits clear the committed source cache before returning page one.
- Table wrapping is disabled and page controls use the existing bilingual theme.

The same cache/paging/lazy-preview behavior is maintained in the standalone English project copy. The current unified English URL uses the canonical runtime in `E:\桌面\SSBR`, so that implementation is the authoritative live path.

## Verification evidence

- Canonical full suite: 202 passed; only two pre-existing FastAPI `on_event` deprecation warnings.
- English full suite: all tests passed.
- Canonical focused bilingual/database checks: 15 passed.
- Eight concurrent cold readers: all returned 198 documents; exactly three source indexes were built once each.
- Before: refresh 1.99–2.23 s, 198 rows, 50,273 row bytes, 2,812 preview characters.
- After direct warm callback: 0.12 s, 25 rows, 2,730 row bytes, 19 preview characters in Chinese locale.
- Live English Gradio protocol after restart: cold 2.26 s, warm 0.33 s, 25 rows, 25 choices, no selected document, 67-character prompt, page 1 of 8; next page 0.49 s.
- Live explicit journal refresh: 0.85 s for 68 documents, returning page 1 of 3.
- Warm HTTP shell/database/config endpoints: 4–27 ms.
- Post-restart English service log: 34 database requests, zero traceback/error/type failures.

The in-app browser inspection channel itself repeatedly timed out while attaching to newly created tabs, including after the server had completed its callbacks. Server logs and the real Gradio client protocol confirm successful page and callback completion; the browser-control failure was not accompanied by an SSBR exception.
