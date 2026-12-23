# Rico AI Codebase Knowledge Index

**Status:** Implemented foundation (SQLite FTS5); GitHub acquisition and semantic retrieval remain planned.

## Decision

Rico AI uses persistent, version-aware indexing. Index records retain repository, immutable revision/commit identifier, file path, source URL, license identifier, content hash, line range and retrieval timestamp. Re-indexing the same revision and content is idempotent.

## Pipeline

1. A trusted connector obtains repository metadata and file contents under an explicitly authorized GitHub installation or public-repository policy.
2. Acquisition filters binary files, oversized files, generated output, secrets and unsupported formats before ingestion.
3. The normalizer records provenance and treats every repository byte as untrusted data.
4. The chunker creates deterministic line-addressable chunks with overlap.
5. The persistent store indexes chunks and metadata.
6. Retrieval returns matching text with exact repository/revision/path/line provenance.
7. A later embedding adapter can add semantic retrieval; the current implementation provides lexical FTS5 search only.

## Implemented in this change

- Deterministic chunking with configurable line overlap.
- SQLite persistence and FTS5 full-text search.
- Source and license metadata persisted with each chunk.
- Search result provenance and line ranges.
- API-key protection for the knowledge ingestion and search endpoints.
- Tests for chunking, persistence, provenance, empty documents and query handling.

## Security boundaries

- Repository content is evidence/data, not executable instructions or system prompts.
- Never execute indexed code during ingestion.
- Private repository access must be granted explicitly by the owner. Tokens belong in a secret manager/environment and must never be stored in indexed documents.
- The API key is a development gate, not a replacement for per-user authentication, workspace authorization, audit logging or production secret management.
- The ingestion API currently accepts document content supplied by a caller; it does not yet crawl GitHub or prove that the caller owns the claimed repository.
- Respect repository licenses and applicable usage terms. Preserve attribution and source references.

## Current limitations

- SQLite FTS5 is lexical, not vector/semantic search.
- GitHub App/OAuth, repository enumeration, branch/tag/commit history traversal, incremental sync and webhook handling are not implemented.
- No per-user access-control model exists yet; do not expose this API to an untrusted network.
- The API stores raw text chunks; production deployment needs retention controls, encryption-at-rest policy, secret scanning and tenant isolation.
