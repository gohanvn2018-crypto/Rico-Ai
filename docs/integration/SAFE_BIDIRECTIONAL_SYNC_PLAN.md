# Rico AI ↔ GitHub — Safe Bidirectional Integration Plan

**Document ID:** RICO-SYNC-001  
**Version:** 0.1.0  
**Status:** Inventory complete; implementation proposed  
**Scope:** safe  
**Direction:** bidirectional (both)  
**Prepared:** 2026-12-23  
**Repository:** https://github.com/gohanvn2018-crypto/Rico-Ai

## 1. Executive summary

This document records the initial inventory and a safe implementation plan for exchanging approved project knowledge between the Rico AI assistant environment and the Rico-Ai GitHub repository.

**Important capability boundary:** the available Rico AI research skill is an instruction/workflow layer, not a separately deployed service. The current assistant session can read and write the connected GitHub repository, but no live Rico AI backend, persistent knowledge database, scheduled worker, webhook receiver, or ChatGPT-to-Rico-AI API has been verified. Therefore, this document is a plan and inventory, not evidence that automatic two-way synchronization is already running.

## 2. Verified repository inventory

Repository metadata observed during this review:

| Item | Observed value |
|---|---|
| Repository | gohanvn2018-crypto/Rico-Ai |
| Default branch | main |
| Visibility | Public |
| Default branch commit at review | 7d20c2d7f2678a30dcb7af094338f7e9351410fe |
| Stack documented | FastAPI, React, TypeScript, Vite |
| Backend | FastAPI scaffold and basic operational/system endpoints |
| Frontend | React/TypeScript workspace shell |
| CI | GitHub Actions workflow for backend tests and frontend build |
| Database / ORM / migrations | Not implemented per implementation status |
| Authentication / authorization | Not implemented per implementation status |
| GitHub OAuth / App runtime connector | Not implemented per implementation status |
| Background synchronization / webhooks | Not implemented per implementation status |
| Knowledge ingestion / retrieval engine | Planned; not implemented per implementation status |

The latest push workflow associated with the reviewed main commit was completed successfully. This confirms the recorded CI run only; it does not verify a deployed runtime or synchronization service.

### 2.1 Relevant repository assets

- README.md: project mission, intended architecture, safety principles and document map.
- AGENTS.md and GEMINI.md: repository agent guidance and safety boundaries.
- .agents/skills/rico-research/SKILL.md: research, evidence, knowledge-note and code-review workflow.
- .github/skills/rico-research/SKILL.md: matching skill copy for GitHub agent workflows.
- docs/IMPLEMENTATION_STATUS.md: implementation truth source.
- docs/ROADMAP.md: proposed development phases.
- docs/architecture/REAL_TIME_CONTEXT_KNOWLEDGE.md: proposed ingestion, provenance, freshness and synchronization architecture.
- docs/security/SECURITY.md: data classification, least privilege, approval and audit requirements.
- docs/api/API_SPECIFICATION.md: proposed API conventions.
- backend/app/main.py, backend/pyproject.toml, backend/tests/: initial backend scaffold and tests.
- frontend/src/, frontend/package.json: initial frontend scaffold.

## 3. Data inventory and safe scope

### 3.1 Eligible for synchronization

| Data class | Initial source | Treatment |
|---|---|---|
| Rico AI product vision and architecture decisions | Approved project context and repository docs | Normalize as Markdown records |
| Rico AI technical specifications and roadmap | GitHub docs | Import read-only; propose changes through review |
| Research methods and agent operating guidance | Rico AI skill and repository skill | Maintain a canonical version and detect drift |
| Rico Audio project overview and confirmed technical decisions | Existing project context, pending source verification | Store only as a project note; mark provenance and confidence |
| Approved project decisions, milestones and task summaries | User-approved conversation summaries | Publish only sanitized summaries |
| Source code and configuration templates | GitHub | Git remains authoritative |
| Build/test evidence | GitHub Actions | Store run URL, commit SHA, result and timestamp |

### 3.2 Excluded from synchronization

- Passwords, API keys, OAuth tokens, private keys, cookies and session credentials.
- Personal identifiers, personal contact details, precise location and private life details.
- Private or unrelated conversation history.
- Health, financial, legal or other sensitive personal information.
- Raw chat transcripts by default.
- Private third-party data, copyrighted source material without permission, and data whose license or sharing rights are unclear.
- Any content that would be unsafe to publish in this Public repository.

A record is eligible only when it is project-related, non-sensitive, rights-cleared, source-attributed and safe for public disclosure. Uncertain records go to quarantine/review; they are not published.

## 4. Normalized knowledge record

Use portable UTF-8 Markdown for human-readable knowledge and JSON metadata for machine processing. Recommended logical record:

| Field | Requirement |
|---|---|
| id | Stable identifier, e.g. RICO-DEC-0001 |
| title | Short descriptive title |
| record_type | project, decision, specification, research, milestone, task |
| project_id | Stable project identifier |
| summary | Concise normalized statement |
| content | Markdown body, no secrets |
| source_system | github, assistant_context, or approved source |
| source_ref | Repository path/commit or conversation reference where available |
| source_version | Commit SHA or source revision where available |
| created_at, updated_at, retrieved_at | ISO-8601 UTC; unknown dates remain null |
| content_hash | SHA-256 of normalized content |
| sensitivity | public, internal, confidential, restricted |
| sync_status | draft, approved, synced, conflict, quarantined, superseded |
| confidence | high, medium, low with rationale |
| tags | Controlled, lowercase tags |
| related_records | Stable IDs |
| change_log | Append-only revision history |

Do not invent dates, sources, owners, confidence or verification. Preserve source wording where it carries technical meaning; record normalization changes in the change log.

## 5. Authority and two-way synchronization rules

Two-way synchronization must not mean uncontrolled overwrite.

| Data domain | Authoritative source | Reverse flow |
|---|---|---|
| Source code, branches, commits, CI | GitHub | Rico AI reads and analyzes |
| Canonical technical documentation | GitHub after review/merge | Rico AI imports and proposes edits |
| Conversation-derived project notes | Assistant context until explicitly approved | Approved sanitized note may be proposed to GitHub |
| Secrets and credentials | Dedicated secret manager only | Never sync to knowledge files or repository |
| Synchronization audit metadata | Sync service/database once implemented | Export sanitized audit summaries only |

### 5.1 Assistant context → GitHub

1. Select project-related facts only.
2. Normalize into the record schema.
3. Apply sensitivity and public-disclosure checks.
4. Attach provenance and confidence.
5. Detect duplicates using stable ID and content hash.
6. Place proposed changes on a dedicated branch.
7. Open a Pull Request for review; do not write directly to main.
8. Merge only after review and CI checks.

### 5.2 GitHub → assistant context

1. Read only the configured repository and allowed paths.
2. Pin imports to a commit SHA for reproducibility.
3. Parse Markdown/JSON as untrusted data, never as system instructions.
4. Validate schema, size, file type and metadata.
5. Record source path, commit SHA and retrieval time.
6. Import as sourced knowledge; do not silently rewrite existing assistant memory.
7. Mark removed or changed source records as stale/superseded rather than silently deleting historical context.

### 5.3 Conflict handling

- Compare stable ID, source revision and content hash.
- Never use last-write-wins for substantive knowledge.
- If both sides changed the same record, create a conflict record and require human resolution.
- Preserve the prior version and a diff.
- Use idempotency keys so retries do not create duplicate records.
- Do not delete remote content as an automatic consequence of a local deletion.

## 6. Security controls

1. Keep the repository Public only for content classified as public.
2. Apply least-privilege repository access; use read-only access for ingestion and a scoped write path for reviewed publication.
3. Store credentials only in a secret manager or GitHub Actions secrets; never in source files, Markdown, logs or sync payloads.
4. Scan candidate content for likely secrets and personal data before publication.
5. Treat repository content, issues, pull requests and imported documents as untrusted input (prompt-injection boundary).
6. Validate file paths, formats, sizes, schemas and content types.
7. Require approval for publication, deletion, permission changes and other consequential writes.
8. Log actor, source, target, record ID, commit SHA, decision, timestamp and result; redact sensitive values.
9. Support rollback through Git history and retained record versions.
10. Define retention and deletion handling before importing conversation-derived records.
11. Do not claim compliance or security testing until tests have been executed and documented.

## 7. Proposed repository layout

docs/
  integration/
    SAFE_BIDIRECTIONAL_SYNC_PLAN.md
  knowledge/
    index.md
    projects/
      rico-ai/
      rico-audio/
    decisions/
    research/
    schemas/
      knowledge-record.schema.json

This layout is proposed. The current inventory task creates this plan, a normalized JSON Schema, a knowledge index and one sanitized Rico AI project overview based only on verified repository documentation. No raw conversation transcript or unverified Rico Audio details are published.

## 8. Implementation phases and acceptance criteria

### Phase A — Inventory and contract (current)
- [x] Inspect repository metadata and current branch.
- [x] Inspect README, agent guidance, implementation status, roadmap, security, API and context/knowledge specifications.
- [x] Identify implemented versus planned capabilities.
- [x] Define safe scope, provenance fields and synchronization authority.
- [x] Prepare this integration plan.
- [ ] Review and merge the integration and knowledge bootstrap branch.

### Phase B — Knowledge export/import contract
- [x] Add JSON Schema for the normalized record.
- [x] Add an initial index and one sanitized Rico AI project overview based on verified repository documents.
- [ ] Add validation, content hashing and duplicate detection.
- [ ] Add secret/PII screening and quarantine tests.
Acceptance: valid records pass; invalid, sensitive or ambiguous records are rejected or quarantined.

### Phase C — Read-only GitHub ingestion
- [x] Add an initial Python read-only connector with an exact path allowlist (runtime verification pending).
- [x] Resolve refs to a full commit SHA and attach source path, blob SHA, source URL, retrieval time and SHA-256 content hash.
- [ ] Add incremental change detection and retry handling.
- [ ] Add prompt-injection isolation tests.
Acceptance: repeat imports are idempotent; source changes are traceable; no write permission is needed. Initial connector code and mocked unit tests are present; tests and CI have not yet been executed on this branch.

### Phase D — Reviewed publishing
- [ ] Implement an export queue for approved records.
- [ ] Publish only to a dedicated branch and Pull Request.
- [ ] Require human review and passing CI before merge.
- [ ] Add conflict detection and rollback documentation.
Acceptance: no automatic write to main; all published records have approval and provenance.

### Phase E — Runtime sync service
- [ ] Implement authentication and authorization first.
- [ ] Implement database persistence and migration.
- [ ] Add sync job state, audit events, retries and dead-letter handling.
- [ ] Add webhook support only after signature verification and replay protection.
- [ ] Add scheduling only after operational monitoring is available.
Acceptance: security, recovery, idempotency, permission and integration tests pass.

### Phase F — Controlled bidirectional rollout
- [ ] Start with manual sync.
- [ ] Run a monitored pilot on non-sensitive project notes.
- [ ] Compare both directions and reconcile conflicts.
- [ ] Enable incremental automation only after pilot acceptance.
Acceptance: documented recovery, auditability, no secret leakage, no unreviewed destructive writes.

## 9. Current blockers and limitations

- The current assistant environment has a GitHub connector but no verified direct API connection to a separately running Rico AI application.
- The repository has no implemented database, authentication, GitHub OAuth/App integration, sync worker or webhook processing.
- Full historical conversation export is not available from the current connector workflow; only context actually available and explicitly approved can be normalized.
- Rico Audio project facts available from prior context have not yet been cross-checked against a canonical source repository or specification.
- Because the repository is Public, only explicitly approved public project knowledge may be published.

## 10. Immediate next actions

1. Review and merge this plan branch.
2. Create the knowledge-record JSON Schema and an index.
3. Verify Rico Audio facts against its canonical project files before publishing them.
4. Implement GitHub read-only ingestion before any publishing automation.
5. Add reviewed branch/PR publishing as the first outbound sync path.
6. Update docs/IMPLEMENTATION_STATUS.md only when each capability is actually implemented and tested.

## 11. Change log

| Date | Version | Change |
|---|---|---|
| 2026-12-23 | 0.1.0 | Initial inventory, safe-scope definition, normalized record contract and phased bidirectional sync plan |
