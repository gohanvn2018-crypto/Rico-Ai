# GitHub Intelligence – Reference Discovery

## Purpose

The reference-discovery endpoint gives Rico AI a bounded, read-only view of a repository's branches, tags and recent commit metadata. It is a planning and provenance feature; it does not index historical source files.

## API

`GET /api/v1/github/repositories/{owner}/{name}/refs?commit_limit=20`

Required header: `X-API-Key`. The repository must be present in `RICO_GITHUB_ALLOWED_REPOSITORIES`. Private repositories additionally require an owner-authorized, fine-grained read-only `GITHUB_TOKEN`.

- Lists up to 100 branch names and commit SHAs from the first GitHub API page.
- Lists up to 100 tag names and commit SHAs from the first GitHub API page.
- Lists at most 50 recent commits (configurable per request, default 20).
- Returns immutable commit SHAs and a short first-line message for provenance.
- Does not fetch source blobs, write to GitHub, execute repository content, or claim that the returned commits are the complete history.
- Surfaces rate-limit exhaustion as an explicit error; it does not silently return partial history.

## Versioning and data retention

The existing knowledge chunk identity includes repository, immutable revision, path, starting line and content digest. Therefore, indexing a new commit creates revision-scoped chunks instead of overwriting chunks from earlier commits. Re-indexing the same exact revision/content is idempotent. No automatic deletion of older revision data is performed.

## Current boundaries

This is metadata discovery, not historical indexing or incremental synchronization. Branch/tag pagination, commit-history pagination, diff-based blob retrieval, durable jobs, retries/resume, webhook sync and per-user GitHub App authorization remain future work. The default-branch snapshot index endpoint remains intended for small development scans only.
