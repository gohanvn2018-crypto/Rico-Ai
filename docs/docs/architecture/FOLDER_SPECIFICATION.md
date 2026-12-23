# RICO AI – FOLDER SPECIFICATION

**Document ID:** RICO-DOC-001  
**Version:** 1.0.0  
**Status:** Proposed  
**Project:** Rico AI

## 1. Purpose

This document defines the repository structure, module responsibilities, boundaries, dependencies and development standards of Rico AI.

## 2. Architecture Principles

- Modular Monolith.
- Separation of Concerns.
- Single Responsibility Principle.
- Dependency Inversion.
- Reusability.
- Secure by Design.
- Testability.
- Data Provenance.
- Human Approval for Critical Actions.

## 3. Root Directory Responsibilities

| Directory | Responsibility |
|---|---|
| docs | Technical documentation |
| backend | Backend application |
| frontend | User interface |
| knowledge | Knowledge organization |
| sources | Source registry |
| ingestion | Data ingestion |
| retrieval | Knowledge retrieval |
| knowledge_graph | Knowledge relationships |
| sync | Data synchronization |
| evaluation | Quality evaluation |
| tests | Automated testing |
| scripts | Development automation |
| migrations | Database migrations |
| .github | GitHub automation |

## 4. Module Responsibilities

### 4.1 Backend

Responsible for business logic, API processing, authorization, agent execution and application services.

### 4.2 Frontend

Responsible for user interaction, workspace, dashboards, project management and application settings.

### 4.3 Knowledge

Responsible for organizing technical knowledge into reusable and traceable categories.

### 4.4 Sources

Responsible for registering external sources, metadata, licenses and source trust levels.

### 4.5 Ingestion

Responsible for acquiring, parsing, normalizing, validating and importing permitted data.

### 4.6 Retrieval

Responsible for keyword search, semantic search, ranking, context assembly and citations.

### 4.7 Knowledge Graph

Responsible for representing entities, concepts and their relationships.

### 4.8 Sync

Responsible for scheduled source checks, webhooks, background tasks and freshness monitoring.

### 4.9 Evaluation

Responsible for measuring accuracy, retrieval quality, citation quality, latency and reliability.

### 4.10 Tests

Responsible for unit, integration, end-to-end and security testing.

## 5. Data Governance

Every knowledge record should preserve:

- Source identifier.
- Canonical URL.
- Retrieval timestamp.
- Publication timestamp when available.
- Source version.
- Content hash.
- License information.
- Verification status.
- Freshness status.
- Related knowledge identifiers.

## 6. Security Requirements

- Never commit API keys or passwords.
- Use environment variables or secret management.
- Apply least-privilege permissions.
- Validate external input.
- Treat retrieved content as untrusted data.
- Require approval for critical write operations.
- Maintain audit logs.

## 7. Development Requirements

Every module must define:

- Responsibility.
- Input and output.
- Dependencies.
- Error handling.
- Testing requirements.
- Documentation requirements.

## 8. Change Management

Changes to architecture, module boundaries, APIs, security or database structures must be reviewed and documented before merging.

## 9. Acceptance Criteria

- Every module has a documented responsibility.
- Module boundaries are defined.
- Data flows are documented.
- Security requirements are established.
- Testing requirements are established.
- Implementation status is verified separately from architectural plans.

## 10. Implementation Status

This document describes the target architecture. It does not claim that the proposed modules have already been implemented or deployed.
