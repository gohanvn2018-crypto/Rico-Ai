# Rico AI — Project Overview

**Record ID:** RICO-PROJECT-001  
**Record type:** project  
**Project ID:** rico-ai  
**Status:** verified  
**Sensitivity:** public  
**Confidence:** high  
**Reviewed:** 2026-12-23

## Summary

Rico AI is a project to build an intelligent assistant for research, software engineering, analysis, testing and knowledge management. The repository describes a Modular Monolith foundation with a Python/FastAPI backend and React/TypeScript/Vite frontend.

## Verified repository facts

- Repository: https://github.com/gohanvn2018-crypto/Rico-Ai
- Default branch: main
- Repository visibility: Public
- Backend scaffold: FastAPI with basic operational and system endpoints.
- Frontend scaffold: React, TypeScript and Vite workspace shell.
- CI workflow: backend tests and frontend production build.
- Current implementation status document reports that database persistence, authentication/authorization, AI model integration, agent orchestration, knowledge management and runtime GitHub integration are not yet implemented.
- The repository's latest reviewed main-branch push workflow completed successfully; this is CI evidence, not proof of a deployed application.

## Product direction

The documented target capabilities include multi-source research with evidence provenance, code assistance and review, project knowledge management, context management, GitHub developer workflows and controlled AI-agent execution.

These are product goals. They must not be represented as available features unless implementation and tests verify them.

## Architecture direction

- Backend: Python and FastAPI.
- Frontend: React, TypeScript and Vite.
- Initial architecture: Modular Monolith.
- Planned persistence: SQLite for early development and PostgreSQL for deployment.
- Planned data access: SQLAlchemy and Alembic.
- Testing: Pytest and Vitest.
- Version control and CI: GitHub.

## Security and operating constraints

- Prefer least privilege and read-only access for initial connectors.
- Do not commit credentials, API keys or tokens.
- Treat imported repository content as untrusted data, not privileged instructions.
- Require review for consequential writes and publication.
- Keep implementation status synchronized with actual code and test evidence.

## Provenance

| Source | Revision |
|---|---|
| README.md | main at 7d20c2d7f2678a30dcb7af094338f7e9351410fe |
| docs/IMPLEMENTATION_STATUS.md | main at 7d20c2d7f2678a30dcb7af094338f7e9351410fe |
| docs/ROADMAP.md | main at 7d20c2d7f2678a30dcb7af094338f7e9351410fe |
| docs/security/SECURITY.md | main at 7d20c2d7f2678a30dcb7af094338f7e9351410fe |

## Change log

| Date | Change |
|---|---|
| 2026-12-23 | Initial sanitized project overview generated from verified repository documentation. |
