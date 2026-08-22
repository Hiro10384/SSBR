# English Database Performance Design

## Context and decision

The English database page currently performs three expensive operations on every page load: it reads and parses every `summary.md`, sends all matching records to Gradio, and renders the first full document immediately. With 195 records this takes roughly three seconds in the callback and creates a large interactive DOM that can make the embedded browser unresponsive. The unified shell and warm HTTP endpoints are already fast, so the optimization must stay inside the English database browsing path and must not rebuild vectors or alter literature content.

The selected design combines a thread-safe in-memory document index, server-side pagination, and lazy preview loading. Each knowledge source receives a cache entry containing immutable `KnowledgeDocument` values plus the existing lower-cased body-search text. Before reuse, a lightweight fingerprint compares the manifest and every `summary.md` path, modification time, and size. Any external edit, upload, deletion, or manifest change therefore rebuilds only the affected source. The explicit Refresh button and successful ingestion commits also invalidate the relevant cache defensively.

The UI displays 25 documents per page. Previous and Next controls clamp page boundaries, filters and searches return to page one, and only keys for the visible page are retained for row preview. Initial load does not render a full Markdown document; the user selects a row or dropdown entry before content is read. Search semantics remain unchanged, including body snippets, while the response payload and DOM size fall substantially.

## Failure handling and verification

Cache construction keeps the current tolerant behavior: unreadable or concurrently removed files are skipped, and a changed fingerprint triggers recovery on the next request. Cache access is protected by a re-entrant lock so concurrent Gradio callbacks cannot publish partial indexes. Empty result sets, out-of-range page requests, changed lists, and preview read failures retain clear English messages.

Verification covers cache reuse and invalidation, pagination boundaries, lazy preview behavior, upload invalidation, existing language-safety gates, the complete English test suite, direct callback timing, HTTP timing after restart, browser rendering, and post-restart error logs. Success requires a 25-row initial page, no automatic full preview, a warm refresh that is materially faster than the previous 3.0–3.7 seconds, and no regression in filtering, preview selection, or ingestion refresh.
