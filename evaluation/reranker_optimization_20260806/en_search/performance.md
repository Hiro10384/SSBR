# SSBR Current Three-Library System Performance Report

**Generated at**: 2026-08-06T19:06:15.979379
**Dataset version**: 2026-08-06.current-three-library.v1
**Active batch**: 20260723_unified_three_library_v1
**Documents**: journal=76, thesis=77, patent=26
**Indexed chunks**: 12664
**LLM**: qwen3.7-flash-2026-07-15
**Embedding**: text-embedding-v4
**Reranker**: BAAI/bge-reranker-base

## Summary

| Stage | Runs | Mean ms | P50 ms | P95 ms | Min ms | Max ms |
|---|---:|---:|---:|---:|---:|---:|
| Raw three-library retrieval | 10 | 738 | 496 | 2006 | 211 | 2710 |
| Retrieval + rerank | 10 | 84976 | 21510 | 237103 | 15261 | 237511 |
| Ordinary QA | 0 | 0 | 0 | 0 | 0 | 0 |
| Synthesis | 0 | 0 | 0 | 0 | 0 | 0 |

- Engine initialization: 7 ms
- Warm-up: 15959 ms
- Working set: 71.9 MB before, 3038.5 MB peak, 3038.5 MB after
- Retrieval source coverage: 100.0%
- Ordinary-QA source coverage: 0.0%
- Synthesis source coverage: 0.0%
- Retrieval expected-record recall: 100.0%
- Ordinary-QA expected-record recall: 0.0%
- Synthesis expected-record recall: 0.0%

## Detailed records

| Stage | Case ID | Category | Query | Time ms | Source coverage | Record recall | Sources | Status |
|---|---|---|---|---:|---:|---:|---|---|
| raw_search | CUR-001 | journal_pure | How does amino functionalization in Journal-071 change silica dispersion and tire dynamic performance? | 713 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-001 | journal_pure | How does amino functionalization in Journal-071 change silica dispersion and tire dynamic performance? | 22135 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-002 | journal_pure | What mechanism and dynamic-performance advantages does the VOC-free BEP coupling agent in Journal-029 have over Si-69? | 211 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-002 | journal_pure | What mechanism and dynamic-performance advantages does the VOC-free BEP coupling agent in Journal-029 have over Si-69? | 19978 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-003 | thesis_pure | What end-capping conditions and efficiencies are recommended for POSS dual-end functionalized SSBR in Thesis-014? | 1145 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-003 | thesis_pure | What end-capping conditions and efficiencies are recommended for POSS dual-end functionalized SSBR in Thesis-014? | 234961 | 100.0% | 100.0% | thesis | PASS |
| raw_search | CUR-004 | thesis_pure | How does Thesis-035 assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent? | 689 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-004 | thesis_pure | How does Thesis-035 assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent? | 237511 | 100.0% | 100.0% | thesis | PASS |
| raw_search | CUR-005 | patent_pure | Which key process windows does Patent-001 claim for an end-functionalized SSBR/silica composite, and what dynamic performance is reported for Example 1? | 254 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-005 | patent_pure | Which key process windows does Patent-001 claim for an end-functionalized SSBR/silica composite, and what dynamic performance is reported for Example 1? | 236605 | 100.0% | 100.0% | patent | PASS |
| raw_search | CUR-006 | patent_pure | What are the formulation boundaries of the low-Tg functionalized SBR tread in Patent-026, and does Example W1 improve the braking/rolling-resistance balance? | 2710 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-006 | patent_pure | What are the formulation boundaries of the low-Tg functionalized SBR tread in Patent-026, and does Example W1 improve the braking/rolling-resistance balance? | 23791 | 100.0% | 100.0% | patent | PASS |
| raw_search | CUR-007 | journal_thesis | Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route for VOC-free silica interface modification. | 385 | 100.0% | 100.0% | journal, thesis | PASS |
| reranked_search | CUR-007 | journal_thesis | Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route for VOC-free silica interface modification. | 20347 | 100.0% | 100.0% | journal, thesis | PASS |
| raw_search | CUR-008 | journal_patent | Synthesize the amino-functional routes in Journal-071 and Patent-026: how do they act in silica systems, and what evidence does each provide? | 336 | 100.0% | 100.0% | journal, patent | PASS |
| reranked_search | CUR-008 | journal_patent | Synthesize the amino-functional routes in Journal-071 and Patent-026: how do they act in silica systems, and what evidence does each provide? | 20886 | 100.0% | 100.0% | journal, patent | PASS |
| raw_search | CUR-009 | thesis_patent | How does the ESSBR preparation evidence in Patent-002 complement the composite-application evidence in Thesis-035? | 328 | 100.0% | 100.0% | patent, thesis | PASS |
| reranked_search | CUR-009 | thesis_patent | How does the ESSBR preparation evidence in Patent-002 complement the composite-application evidence in Thesis-035? | 15261 | 100.0% | 100.0% | patent, thesis | PASS |
| raw_search | CUR-010 | three_library | Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on the mechanisms and quantitative effects of amino functionalization, siloxane additives, and halosilane end-capping for improving the SSBR/silica interface. | 607 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| reranked_search | CUR-010 | three_library | Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on the mechanisms and quantitative effects of amino functionalization, siloxane additives, and halosilane end-capping for improving the SSBR/silica interface. | 18287 | 100.0% | 100.0% | journal, patent, thesis | PASS |

## Notes

- Formal runs use the active three-library index, the real reranker, and the real LLM.
- Source coverage checks library types; expected-record recall checks curated current visible IDs.
- Latency includes local-model and external-API time. Timeouts and failures are not hidden.
