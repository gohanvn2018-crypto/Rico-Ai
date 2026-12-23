# Rico AI Implementation Phases

**Product scope:** Both public GitHub repositories and private repositories explicitly authorized by their owners; persistent indexing; all IT disciplines.

| Phase | Scope | Exit criteria | Status |
|---|---|---|---|
| 0 | Foundation, product and security specifications | Docs and CI baseline | Complete (previous delivery) |
| 1A | Persistent codebase knowledge index | Chunking, SQLite FTS5, provenance, API gate, tests | Implemented in current feature branch; CI pending |
| 1B | GitHub source acquisition | Public reads plus GitHub App installation authorization for private repos; file filters and license metadata | Planned |
| 1C | Version-aware incremental sync | Branch/tag/commit snapshots, diff-aware updates, retries and webhook reconciliation | Planned |
| 2 | Database and identity | PostgreSQL, migrations, authentication, tenant/workspace authorization | Planned |
| 3 | AI provider and chat | Provider abstraction, streaming, usage accounting and conversation persistence | Planned |
| 4 | Agent orchestration | Research, coding, analysis, review, testing and knowledge agents with scoped tools | Planned |
| 5 | Developer intelligence | Language-aware parsing, symbol/dependency graph, code review and test assistance | Planned |
| 6 | All-IT knowledge domains | Domain taxonomy, source registry, provenance and evaluation sets for software, AI/ML, data, cloud, networking, security and IT operations | Planned |
| 7 | VS Code integration | MCP server or extension, scoped credentials, explicit approval for writes | Planned |
| 8 | Production readiness | Security review, load tests, observability, backup/restore and deployment | Planned |

## Definition of complete

A phase is complete only after code is merged, tests run successfully, security and failure cases are evaluated, documentation is updated, and the CI result is green. A design document or unexecuted test is not evidence of completion.

## Indexing policy

"Both" does not mean unrestricted access to every private repository. Public repositories may be selected for indexing subject to license and source policies. Private repositories are indexed only after the owner explicitly authorizes the GitHub App/OAuth scopes. "All IT" is the product taxonomy, not a claim that all domains are already indexed or supported by trained models.
