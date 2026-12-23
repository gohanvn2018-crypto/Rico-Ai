# GitHub Read-only Connector

**Status:** Initial implementation committed for review; execution not yet verified.  
**Scope:** Public repository ingestion only.  
**Write access:** None.

## Contract

The backend connector in `backend/app/integrations/github_readonly.py` uses the GitHub REST API and Python standard library. It resolves a branch or tag once to a full commit SHA, then fetches only configured repository-relative file paths using that immutable SHA.

Default allowlist:
- `README.md`
- `docs/ROADMAP.md`
- `docs/knowledge/index.md`
- `docs/knowledge/schemas/knowledge-record.schema.json`
- `docs/knowledge/projects/rico-ai/PROJECT_OVERVIEW.md`
- `docs/architecture/REAL_TIME_CONTEXT_KNOWLEDGE.md`
- `docs/security/SECURITY.md`

## Safety properties

- GET-only GitHub requests; no GitHub write endpoint is implemented.
- Exact path allowlist; caller cannot broaden it per request.
- Full 40-character commit SHA required for content retrieval.
- File-size limits and UTF-8/base64 validation.
- Provenance includes repository path, immutable commit SHA, blob SHA, source URL, retrieval timestamp and SHA-256 content hash.
- Imported content remains untrusted data and must not be interpreted as agent instructions.
- Optional token is read by the caller from its secret store/environment; never hardcode credentials.

## Usage

```python
import os
from app.integrations.github_readonly import GitHubReadOnlyConnector

connector = GitHubReadOnlyConnector(
    "gohanvn2018-crypto/Rico-Ai",
    token=os.getenv("GITHUB_READ_TOKEN"),  # optional for public repositories
)
snapshot = connector.fetch_snapshot(ref="main")
for document in snapshot.documents:
    print(document.path, document.source_commit, document.content_sha256)
```

The returned snapshot is an in-memory import result only. It does not persist to a database, update assistant memory, schedule polling, process webhooks or publish changes to GitHub.

## Verification

Run from `backend/`:

```powershell
pip install -e ".[dev]"
pytest
```

The tests use mocked HTTP responses and do not contact GitHub. Runtime behavior and CI status must be confirmed by an actual test run.
