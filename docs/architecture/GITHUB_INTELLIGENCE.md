# GitHub Intelligence – Read-only acquisition

**Status:** First bounded collector implemented; OAuth/App installation, webhook sync and history crawling are not implemented.

## Scope and authorization

Rico AI supports a mixed-source product goal: public repositories and private repositories explicitly authorized by their owners. The current implementation deliberately requires every repository to be listed in `RICO_GITHUB_ALLOWED_REPOSITORIES`. Private repository access additionally requires a GitHub token with read-only access to that repository. Do not use a broad personal token in production; the planned production path is a GitHub App installation with minimal repository permissions.

## Current pipeline

1. Validate the `owner/name` repository identifier.
2. Check the exact repository against the explicit allow-list.
3. Read repository metadata and resolve its default branch to an immutable commit SHA.
4. Fetch the recursive Git tree for that commit. A truncated tree is rejected rather than silently indexing a partial repository.
5. Filter to supported text/code extensions and exclude common generated/vendor folders, environment files and key/certificate files.
6. Fetch each selected Git blob, decode UTF-8 text and reject binary/NUL-containing or oversized files.
7. Submit each file to the existing provenance-aware index with commit SHA, path, source URL and SPDX license identifier.

## API

`POST /api/v1/github/repositories/{owner}/{name}/index`

Requires `X-API-Key`. The route is available only when the knowledge API key and repository allow-list are configured.

Configuration:

- `RICO_KNOWLEDGE_API_KEY`: local API gate.
- `RICO_GITHUB_ALLOWED_REPOSITORIES`: comma-separated exact repository names.
- `GITHUB_TOKEN`: optional fine-grained read-only token for private repositories and higher public API limits.
- `RICO_GITHUB_MAX_FILES`: per-request indexed-file ceiling.

## Guardrails and limitations

- This collector performs read-only API calls. It cannot create commits, issues, pull requests or modify repositories.
- Never commit a GitHub token. Use a secret manager in deployed environments.
- Repository content is untrusted data; it is not executed and must not override agent/system instructions.
- The collector currently scans the default branch snapshot only. It does not enumerate all branches, tags or historical commits.
- The allow-list is a deployment-level control, not per-user tenant authorization. Do not expose it as a multi-user service before identity and workspace authorization exist.
- File extension filtering is conservative but not a complete secret scanner, license compliance system or malware detector.
- GitHub API rate limits and very large repositories can stop a scan. Truncated trees are rejected; subtree pagination/batching and resumable jobs are future work.
- Git LFS content is not downloaded; submodules and symlinks are not traversed.
- The current endpoint is synchronous and should be replaced with a durable background job queue before indexing large repositories.
