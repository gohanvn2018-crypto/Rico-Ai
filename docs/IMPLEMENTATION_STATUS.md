# RICO AI – IMPLEMENTATION STATUS

**Last reviewed:** 2026-12-23  
**Target branch:** `feature/codebase-indexing-foundation`  
**Overall status:** Persistent lexical index and bounded read-only GitHub default-branch collector implemented; CI verification pending.

## 1. Product decisions

| Decision | Confirmed scope |
|---|---|
| Source coverage | Public GitHub plus private repositories explicitly authorized by their owners |
| Knowledge strategy | Persistent indexing, version-aware provenance and retrieval |
| Expertise | All IT disciplines; software engineering is the first implementation track |

These are product goals, not claims that all sources or domains are already integrated.

## 2. Implemented in this branch

| Capability | Status | Evidence |
|---|---|---|
| Deterministic line-based chunker with overlap | Implemented | `backend/app/knowledge/chunker.py` |
| Provenance-aware document/chunk models | Implemented | `backend/app/knowledge/models.py` |
| Persistent SQLite storage and FTS5 lexical retrieval | Implemented | `backend/app/knowledge/store.py` |
| Knowledge ingestion/search API with API-key gate | Implemented | `backend/app/api/v1/knowledge.py` |
| GitHub repository allow-list and read-only token configuration | Implemented | `backend/app/core/config.py`, `.env.example` |
| Default-branch snapshot collector pinned to commit SHA | Implemented | `backend/app/github/collector.py` |
| File filtering, byte/file limits, UTF-8 validation | Implemented | `backend/app/github/collector.py` |
| GitHub indexing API | Implemented; local gate required | `backend/app/api/v1/github.py` |
| Unit tests for index and collector | Added; execution pending | `backend/tests/test_knowledge_index.py`, `test_github_collector.py`, `test_github_api.py` |
| Architecture and phase documents | Added | `docs/architecture/CODEBASE_KNOWLEDGE_INDEX.md`, `GITHUB_INTELLIGENCE.md`, `IMPLEMENTATION_PHASES.md` |

## 3. API surface

- `POST /api/v1/knowledge/documents` — index caller-supplied document text.
- `GET /api/v1/knowledge/search?q=...` — search indexed chunks.
- `POST /api/v1/github/repositories/{owner}/{name}/index` — read and index an allow-listed repository's default branch.

Knowledge and GitHub indexing endpoints require `X-API-Key`. GitHub acquisition additionally requires the repository to be listed in `RICO_GITHUB_ALLOWED_REPOSITORIES`. Configure `GITHUB_TOKEN` only as a fine-grained read-only token for repositories the owner explicitly authorizes.

## 4. Not implemented yet

- GitHub App/OAuth installation flow and per-user permission grants.
- Repository selection UI and account/workspace-specific allow-lists.
- Branch/tag enumeration, full commit history and diff-aware indexing.
- Webhooks, incremental sync, background jobs, retry/resume and rate-limit scheduling.
- Complete secret scanning, license policy engine and binary/LFS/submodule handling.
- PostgreSQL, migrations, authentication, audit trail and tenant isolation.
- Embeddings, vector database and hybrid semantic retrieval.
- AI provider, chat, agents, code parsing and VS Code MCP/extension.
- Production deployment, monitoring and backup/restore.

## 5. Verification

GitHub Actions run [#20](https://github.com/gohanvn2018-crypto/Rico-Ai/actions/runs/51250375284) validated code commit `38e6cad4588ce2d58eea664bb428406e637d09b2`: backend tests passed and frontend production build passed. An earlier run exposed one invalid-repository validation test; the repository-name validator was tightened and the subsequent run passed. Documentation-only changes after that tested code commit must still pass CI before merge.

## 6. Local verification (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

Configure local secrets in repository-root `.env` (never commit the real values):

```dotenv
RICO_KNOWLEDGE_API_KEY=replace-with-a-long-random-secret
RICO_KNOWLEDGE_DB_PATH=data/rico_knowledge.sqlite3
RICO_GITHUB_ALLOWED_REPOSITORIES=owner/public-repo,owner/private-repo
GITHUB_TOKEN=read-only-fine-grained-token
RICO_GITHUB_MAX_FILES=200
```

Start from `backend` using `uvicorn app.main:app --reload`. The current synchronous GitHub endpoint is intended for small development scans only; do not expose it publicly.

## 7. Next delivery order

1. Run and fix backend tests and frontend build; require green CI.
2. Replace the temporary shared API key with user/workspace authentication and authorization.
3. Implement GitHub App installation onboarding with read-only permissions.
4. Add resumable background indexing jobs and robust rate-limit handling.
5. Add branch/tag/commit history and incremental synchronization.
6. Add PostgreSQL, migrations, embeddings and hybrid retrieval.
7. Add AI provider/chat, agents and approval-gated developer tools.
8. Expand domain-specific corpora and evaluations to all IT disciplines.

## 8. Release rule

A feature is complete only when code, tests, security/error-path checks, documentation and successful CI evidence all exist. A committed implementation with pending CI is **implemented, verification pending**, not complete.
