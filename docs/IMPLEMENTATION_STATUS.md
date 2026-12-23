# RICO AI – IMPLEMENTATION STATUS

**Last reviewed:** 2026-12-23  
**Target branch:** `feature/codebase-indexing-foundation`  
**Overall status:** Foundation plus first persistent lexical indexing slice committed; CI verification pending.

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
| Persistent SQLite storage | Implemented | `backend/app/knowledge/store.py` |
| SQLite FTS5 lexical retrieval | Implemented | `backend/app/knowledge/store.py` |
| Knowledge service | Implemented | `backend/app/knowledge/service.py` |
| Ingestion and search API | Implemented; opt-in API-key gate | `backend/app/api/v1/knowledge.py` |
| Environment configuration | Implemented | `backend/app/core/config.py`, `.env.example` |
| Unit tests | Added; execution pending | `backend/tests/test_knowledge_index.py` |
| Architecture and phase documents | Added | `docs/architecture/CODEBASE_KNOWLEDGE_INDEX.md`, `IMPLEMENTATION_PHASES.md` |

### API surface

- `POST /api/v1/knowledge/documents` — index caller-supplied document text.
- `GET /api/v1/knowledge/search?q=...` — search indexed chunks.

Both endpoints require `X-API-Key` and return HTTP 503 until `RICO_KNOWLEDGE_API_KEY` is configured. The API key is only a temporary single-secret gate; it is not production authentication or tenant authorization.

## 3. Not implemented yet

- GitHub App/OAuth and repository permission grants.
- Automatic public/private repository enumeration and source acquisition.
- Branch, tag and full commit-history traversal.
- Incremental sync, webhook ingestion and retry queue.
- File-type/binary/generated-file filtering and secret scanning at acquisition.
- PostgreSQL, SQLAlchemy, Alembic and tenant isolation.
- Embeddings, vector database and hybrid semantic retrieval.
- AI provider, chat, agents, code parsing and VS Code MCP/extension.
- Production authentication, audit trail, deployment and monitoring.

## 4. Verification

The new tests cover chunk line ranges, overlap, persistence across store instances, source provenance, query handling and empty input. They have been committed but **have not yet been confirmed as passing in GitHub Actions**. Do not treat this branch as CI-green until the run reports success.

The previous foundation CI run is not evidence for the new indexing code.

## 5. Local verification (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

To enable the protected knowledge API for local development, set a long random value in the repository-root `.env`:

```dotenv
RICO_KNOWLEDGE_API_KEY=replace-with-a-long-random-secret
RICO_KNOWLEDGE_DB_PATH=data/rico_knowledge.sqlite3
```

Then start the API from `backend` with `uvicorn app.main:app --reload`. Never commit the real API key or expose this temporary API outside a trusted local development environment.

## 6. Next delivery order

1. Verify/fix this branch's backend and frontend CI.
2. Add ingestion file policy, size limits, binary/generated-file exclusions and secret scanning.
3. Implement GitHub App authorization and read-only repository acquisition.
4. Add immutable revision snapshots and incremental synchronization.
5. Add PostgreSQL, migrations, users/workspaces and resource-level authorization.
6. Add embeddings and hybrid retrieval after lexical indexing is stable.
7. Add AI provider/chat, agents and approval-gated developer tools.
8. Expand domain-specific corpora and evaluation to all IT disciplines.

## 7. Release rule

A feature is complete only when code, tests, security/error-path checks, documentation and successful CI evidence all exist. A committed implementation with pending CI is **implemented, verification pending**, not complete.
