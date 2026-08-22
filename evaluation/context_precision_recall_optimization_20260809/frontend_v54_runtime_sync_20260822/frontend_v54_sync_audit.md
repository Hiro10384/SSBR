# V54 bilingual frontend synchronization audit

- Status: **PASS**
- Public URL: `http://localhost:7870`
- Generation model: `qwen3.8-max`
- Judge scope: `evaluation-only: deepseek-v4-pro-0813`

| Check | Status | Evidence |
|---|---:|---|
| project-local roots are distinct | PASS | Chinese and English applications use separate project roots. |
| zh active three-library browser inventory | PASS | localized browser summaries 179/179; journal=76/76 (active); thesis=77/77 (active); patent=26/26 (active) |
| zh active OPENAI_MODEL | PASS | OPENAI_MODEL=qwen3.8-max; expected qwen3.8-max |
| zh template OPENAI_MODEL | PASS | OPENAI_MODEL=qwen3.8-max; expected qwen3.8-max |
| zh active LLM_STREAM | PASS | LLM_STREAM=true; expected true |
| zh template LLM_STREAM | PASS | LLM_STREAM=true; expected true |
| zh active LLM_THINKING_BUDGET | PASS | LLM_THINKING_BUDGET=4096; expected 4096 |
| zh template LLM_THINKING_BUDGET | PASS | LLM_THINKING_BUDGET=4096; expected 4096 |
| zh active QA_ANSWER_THINKING_BUDGET | PASS | QA_ANSWER_THINKING_BUDGET=4096; expected 4096 |
| zh template QA_ANSWER_THINKING_BUDGET | PASS | QA_ANSWER_THINKING_BUDGET=4096; expected 4096 |
| zh active LLM_ENABLE_FALLBACK | PASS | LLM_ENABLE_FALLBACK=false; expected false |
| zh template LLM_ENABLE_FALLBACK | PASS | LLM_ENABLE_FALLBACK=false; expected false |
| zh active RAG_UI_ENABLE_RERANK | PASS | RAG_UI_ENABLE_RERANK=true; expected true |
| zh template RAG_UI_ENABLE_RERANK | PASS | RAG_UI_ENABLE_RERANK=true; expected true |
| zh active RAG_WORKFLOW_VERSION | PASS | RAG_WORKFLOW_VERSION=v2; expected v2 |
| zh template RAG_WORKFLOW_VERSION | PASS | RAG_WORKFLOW_VERSION=v2; expected v2 |
| zh active HF_HOME | PASS | HF_HOME=.cache/huggingface; expected .cache/huggingface |
| zh template HF_HOME | PASS | HF_HOME=.cache/huggingface; expected .cache/huggingface |
| zh active LOCAL_EMBEDDING_MODEL | PASS | LOCAL_EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5; expected BAAI/bge-small-zh-v1.5 |
| zh template LOCAL_EMBEDDING_MODEL | PASS | LOCAL_EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5; expected BAAI/bge-small-zh-v1.5 |
| zh active RERANK_MODEL | PASS | RERANK_MODEL=BAAI/bge-reranker-base; expected BAAI/bge-reranker-base |
| zh template RERANK_MODEL | PASS | RERANK_MODEL=BAAI/bge-reranker-base; expected BAAI/bge-reranker-base |
| zh active RERANK_DEVICE | PASS | RERANK_DEVICE=auto; expected auto |
| zh template RERANK_DEVICE | PASS | RERANK_DEVICE=auto; expected auto |
| zh accepted V54 RERANK_MAX_LENGTH | PASS | RERANK_MAX_LENGTH=512; expected accepted V54 value 512 |
| zh template accepted V54 RERANK_MAX_LENGTH | PASS | RERANK_MAX_LENGTH=512; expected accepted V54 value 512 |
| zh accepted V54 RERANK_BATCH_SIZE | PASS | RERANK_BATCH_SIZE=32; expected accepted V54 value 32 |
| zh template accepted V54 RERANK_BATCH_SIZE | PASS | RERANK_BATCH_SIZE=32; expected accepted V54 value 32 |
| zh accepted V54 RERANK_MAX_DOCUMENT_CHARS | PASS | RERANK_MAX_DOCUMENT_CHARS=3200; expected accepted V54 value 3200 |
| zh template accepted V54 RERANK_MAX_DOCUMENT_CHARS | PASS | RERANK_MAX_DOCUMENT_CHARS=3200; expected accepted V54 value 3200 |
| zh UI full-rerank default | PASS | The frontend defaults to the full reranked QA path. |
| zh project-local QA import | PASS | The UI imports its project-local QA engine. |
| zh complete frontend task routing | PASS | answer, synthesis, search, comparison, and formula routes are preserved. |
| zh judge remains evaluation-only | PASS | No RAGAS judge call is added to the user-facing frontend. |
| zh project-local model asset BAAI/bge-small-zh-v1.5 | PASS | complete local snapshot: 7999e1d3359715c523056ef9478215996d62a620 |
| zh project-local model asset BAAI/bge-reranker-base | PASS | complete local snapshot: 2cfc18c9415c912f9d8155881c133215df768a70 |
| zh V54 candidate and context contract | PASS | 12/24 internal candidates and 20-item/24,000-character selection are active. |
| zh V54 answer-contract routing | PASS | The frontend generator uses selected evidence and the V54 answer contract. |
| en active three-library browser inventory | PASS | localized browser summaries 179/179; journal=76/76 (active); thesis=77/77 (active); patent=26/26 (active) |
| en active OPENAI_MODEL | PASS | OPENAI_MODEL=qwen3.8-max; expected qwen3.8-max |
| en template OPENAI_MODEL | PASS | OPENAI_MODEL=qwen3.8-max; expected qwen3.8-max |
| en active LLM_STREAM | PASS | LLM_STREAM=true; expected true |
| en template LLM_STREAM | PASS | LLM_STREAM=true; expected true |
| en active LLM_THINKING_BUDGET | PASS | LLM_THINKING_BUDGET=4096; expected 4096 |
| en template LLM_THINKING_BUDGET | PASS | LLM_THINKING_BUDGET=4096; expected 4096 |
| en active QA_ANSWER_THINKING_BUDGET | PASS | QA_ANSWER_THINKING_BUDGET=4096; expected 4096 |
| en template QA_ANSWER_THINKING_BUDGET | PASS | QA_ANSWER_THINKING_BUDGET=4096; expected 4096 |
| en active LLM_ENABLE_FALLBACK | PASS | LLM_ENABLE_FALLBACK=false; expected false |
| en template LLM_ENABLE_FALLBACK | PASS | LLM_ENABLE_FALLBACK=false; expected false |
| en active RAG_UI_ENABLE_RERANK | PASS | RAG_UI_ENABLE_RERANK=true; expected true |
| en template RAG_UI_ENABLE_RERANK | PASS | RAG_UI_ENABLE_RERANK=true; expected true |
| en active RAG_WORKFLOW_VERSION | PASS | RAG_WORKFLOW_VERSION=v2; expected v2 |
| en template RAG_WORKFLOW_VERSION | PASS | RAG_WORKFLOW_VERSION=v2; expected v2 |
| en active HF_HOME | PASS | HF_HOME=.cache/huggingface; expected .cache/huggingface |
| en template HF_HOME | PASS | HF_HOME=.cache/huggingface; expected .cache/huggingface |
| en active LOCAL_EMBEDDING_MODEL | PASS | LOCAL_EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5; expected BAAI/bge-small-zh-v1.5 |
| en template LOCAL_EMBEDDING_MODEL | PASS | LOCAL_EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5; expected BAAI/bge-small-zh-v1.5 |
| en active RERANK_MODEL | PASS | RERANK_MODEL=BAAI/bge-reranker-base; expected BAAI/bge-reranker-base |
| en template RERANK_MODEL | PASS | RERANK_MODEL=BAAI/bge-reranker-base; expected BAAI/bge-reranker-base |
| en active RERANK_DEVICE | PASS | RERANK_DEVICE=auto; expected auto |
| en template RERANK_DEVICE | PASS | RERANK_DEVICE=auto; expected auto |
| en accepted V54 RERANK_MAX_LENGTH | PASS | RERANK_MAX_LENGTH=192; expected accepted V54 value 192 |
| en template accepted V54 RERANK_MAX_LENGTH | PASS | RERANK_MAX_LENGTH=192; expected accepted V54 value 192 |
| en accepted V54 RERANK_BATCH_SIZE | PASS | RERANK_BATCH_SIZE=8; expected accepted V54 value 8 |
| en template accepted V54 RERANK_BATCH_SIZE | PASS | RERANK_BATCH_SIZE=8; expected accepted V54 value 8 |
| en accepted V54 RERANK_MAX_DOCUMENT_CHARS | PASS | RERANK_MAX_DOCUMENT_CHARS=1800; expected accepted V54 value 1800 |
| en template accepted V54 RERANK_MAX_DOCUMENT_CHARS | PASS | RERANK_MAX_DOCUMENT_CHARS=1800; expected accepted V54 value 1800 |
| en UI full-rerank default | PASS | The frontend defaults to the full reranked QA path. |
| en project-local QA import | PASS | The UI imports its project-local QA engine. |
| en complete frontend task routing | PASS | answer, synthesis, search, comparison, and formula routes are preserved. |
| en judge remains evaluation-only | PASS | No RAGAS judge call is added to the user-facing frontend. |
| en project-local model asset BAAI/bge-small-zh-v1.5 | PASS | complete local snapshot: 7999e1d3359715c523056ef9478215996d62a620 |
| en project-local model asset BAAI/bge-reranker-base | PASS | complete local snapshot: 2cfc18c9415c912f9d8155881c133215df768a70 |
| en V54 candidate and context contract | PASS | 12/24 internal candidates and 20-item/24,000-character selection are active. |
| en V54 answer-contract routing | PASS | The frontend generator uses selected evidence and the V54 answer contract. |
| bilingual V54 answer-contract parity | PASS | shared SHA-256=58ac60e4ff34ebfe3e6734e113bd3dff2192034e38930a49259288109b062ac4 |
| bilingual strict-ingestion compatibility parity | PASS | Both project-local vector stores can load and rebuild strict RAG v2 caches. |
| unified children use their project-local interpreters | PASS | Each managed child is launched from its own root and virtual environment. |
| English standalone launcher is project-local | PASS | Port 7862 no longer imports or executes the Chinese project. |
| latest public launcher remains unified | PASS | The public URL and bilingual gateway remain unchanged. |
