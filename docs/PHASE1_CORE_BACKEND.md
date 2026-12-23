# Phase 1 — Core Backend

**Status:** Implemented on a review branch; GitHub Actions run #51366451229 passed; awaiting review and merge.  
**Branch:** `feature/phase1-core-backend`  
**Base:** `main` at the reviewed foundation commit.

## Delivered in this branch

- SQLAlchemy 2 database base, engine and request-scoped sessions.
- Alembic migration for users, workspaces, workspace membership and projects.
- SQLite local-development default and PostgreSQL driver support through `DATABASE_URL`.
- Argon2 password hashing and short-lived HS256 access tokens.
- Token-version invalidation on logout.
- Registration, login and current-user endpoints.
- Workspace creation, listing, reading and owner/admin updates.
- Project creation, listing, reading and updates with workspace membership checks.
- Database-aware readiness check.
- Tests for authentication, logout invalidation, workspace/project operations, workspace isolation, blank-name validation and null handling for required fields.
- CI step to apply migrations before backend tests.

## API endpoints implemented

| Method | Endpoint | Access |
|---|---|---|
| POST | `/api/v1/auth/register` | Public; creates account |
| POST | `/api/v1/auth/login` | Public |
| GET | `/api/v1/auth/me` | Authenticated |
| POST | `/api/v1/auth/logout` | Authenticated; invalidates current token version |
| GET / POST | `/api/v1/workspaces` | Authenticated |
| GET / PATCH | `/api/v1/workspaces/{workspace_id}` | Workspace member; update requires owner/admin |
| GET / POST | `/api/v1/workspaces/{workspace_id}/projects` | Member; create requires owner/admin/developer |
| GET / PATCH | `/api/v1/projects/{project_id}` | Workspace member; update requires owner/admin/developer |

## Local Windows setup

Run from the repository root in PowerShell:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item ..\.env.example ..\.env
# Edit ..\.env and replace APP_SECRET_KEY with a unique random value.
python -c "import secrets; print(secrets.token_urlsafe(48))"
alembic upgrade head
pytest
uvicorn app.main:app --reload
```

The API docs are available at `http://127.0.0.1:8000/docs`. Configure the frontend separately using its existing Vite workflow.

For PostgreSQL, set `DATABASE_URL` to a SQLAlchemy URL using the psycopg 3 dialect, for example `postgresql+psycopg://USER:PASSWORD@HOST:5432/DBNAME`. Do not put production credentials in the repository.

## Verification evidence

GitHub Actions run [#51367128922](https://github.com/gohanvn2018-crypto/Rico-Ai/actions/runs/51367128922) completed successfully on code-bearing commit `4574ca6b92d2b3950b7bdcee64c9fd0b151dd00b`. A later commit updated documentation only. The backend job installed dependencies, applied Alembic migrations and passed pytest. The frontend job installed dependencies and completed the production build. This verifies CI on the draft PR branch; it does not prove deployment on the user's PC or a production PostgreSQL service.

## Explicit limitations — not delivered by this phase

- Email verification, password reset, MFA and refresh-token rotation.
- Distributed login rate limiting and brute-force protection.
- Workspace invitation/member-management endpoints and role-change workflows.
- Account deletion and destructive workspace/project deletion.
- Production secret manager, TLS termination and deployment configuration.
- PostgreSQL runtime integration tests; CI currently validates migrations on SQLite.
- Frontend authentication and workspace/project UI integration.
- AI model providers, Agent orchestration and tool execution.

These limitations must not be represented as implemented. Production deployment requires the remaining authentication hardening and operational controls.
