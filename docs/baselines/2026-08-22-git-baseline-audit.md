# SSBR English Workspace Git Baseline Audit (2026-08-22)

## 1. Purpose and safety boundary

This audit prepares the currently runnable workspace as a traceable code baseline. It changes only the Git branch, ignore rules, staging state, and documentation. It does not move, rebuild, overwrite, or delete the formal literature corpus, active indexes, databases, or runtime environment, and it does not push to any remote.

The Git baseline stores source code, safe configuration templates, tests, specifications, and human-readable evaluation evidence. Formal literature and derived indexes are large and may be subject to copyright or access restrictions; they require a separate controlled snapshot and must not be treated as ordinary GitHub content.

## 2. Pre-baseline workspace snapshot

- Repository state: initialized repository with no commits
- Original branch: `master`
- Isolated baseline branch: `codex/baseline-20260822`
- Untracked files: 7,895
- Active batch: `20260723_unified_three_library_v1`
- Active index generation: `gen-20260726111150-90f3bc92`
- `active_batch.json` SHA-256: `37F21A7859517E5E6F0EE7F71528C96021E48C370C53BBA5DC9116C4A2B6A1A6`
- `index_manifest.json` SHA-256: `FBBBF8BD4F3A3C8EC209437097DA6361968CC3B199039E7528265F1B1617387A`

### Untracked-file classification

| Category | Count | Baseline treatment |
|---|---:|---|
| Knowledge sources and interpretations | 5,185 | Include traceable text interpretations; exclude formal corpus directories |
| Binary research assets | 2,046 | Exclude and archive separately |
| Evaluation artifacts | 252 | Include Markdown/CSV/JSON/JSONL/YAML; exclude images, PDFs, databases, logs, and backups |
| Source, tests, and configuration | 214 | Include |
| Documentation | 90 | Include |
| Derived indexes | 72 | Exclude and leave in place |
| Runtime-generated files | 2 | Exclude |
| Sensitive configuration template | 1 | Include only after placeholder validation |
| Other | 33 | Review by purpose before staging |

## 3. Data scale and version boundary

The principal local directories measured during the audit were:

| Directory | Files | Approx. size | Git policy |
|---|---:|---:|---|
| `knowledge_base/` | 5,204 | 5.33 GB | Exclude entirely; create a separate checksummed snapshot |
| `Thesis/` | 499 | 364.40 MB | Exclude; archive formal literature separately |
| `english_literature_kb_extended/` | 320 | 240.94 MB | Exclude |
| `english_literature_kb/` | 635 | 75.58 MB | Exclude |
| `evaluation/` | 610 | 65.20 MB | Include readable evidence; exclude binary/runtime output |

`knowledge_base/` contains approximately 3.38 GB of SQLite data, 941 MB of PDFs, and 822 MB of PNG files. These assets are unsuitable for ordinary Git and cannot be reconstructed from a code commit alone. The active pointer and manifest hashes above bind a future controlled data snapshot to this code baseline.

## 4. Sensitive-information audit

- `.env` contains live service tokens and remains ignored.
- `other/env.txt` contains a live service token and is now ignored; it is not included in the initial commit.
- The Chinese repository history already contains the corresponding sensitive path. A deletion commit does not purge historical copies, so the token must be treated as exposed, rotated before any future publication or sharing, and removed from history through a dedicated cleanup procedure.
- `.env.example` may contain only invalid placeholders and local example values.

This baseline does not rewrite remote history, rotate external credentials, or perform a network push.

## 5. Inclusion and exclusion manifest

Included in Git:

- `scripts/`, `demo/`, `tests/`, project-related `skills/`, and runtime scripts
- `docs/`, `specs/`, READMEs, dependency files, and project configuration
- Small structured/text data under `dataset/` and `dataset_zh_source/`
- Human-readable Markdown, CSV, JSON, JSONL, and YAML evaluation evidence
- Safe templates such as `.env.example`

Excluded but preserved locally:

- Formal literature directories, `knowledge_base/`, and active indexes
- `.env*` except `.env.example`, `other/env.txt`, private keys, and credential files
- SQLite/Chroma databases, model binaries, pickle files, PDFs, evaluation images, and backups
- Virtual environments, caches, logs, temporary directories, test output, Redis dumps, and local tool state

## 6. Restore and backup requirements

Restore the code from the baseline commit, then restore the controlled data snapshot matching the batch ID, index generation, and SHA-256 values above. A complete data snapshot should contain a file manifest with relative paths, byte sizes, SHA-256 values, creation time, database version, and restoration instructions.

Before any future GitHub push, rotate the exposed token and clean the repository history. For a public repository, re-check the copyright and privacy status of paper PDFs, databases, and evaluation datasets.
