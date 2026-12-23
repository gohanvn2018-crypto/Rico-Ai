import base64
import binascii
import re
from datetime import datetime, timezone
from pathlib import PurePosixPath
from typing import Any

import httpx

from app.knowledge.models import SourceDocument
from app.knowledge.service import KnowledgeIndex

_REPOSITORY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,98}/[A-Za-z0-9][A-Za-z0-9_.-]{0,98}$")
_ALLOWED_SUFFIXES = {
    ".py", ".pyi", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs",
    ".java", ".kt", ".kts", ".go", ".rs", ".c", ".h", ".cpp", ".hpp",
    ".cs", ".php", ".rb", ".swift", ".scala", ".sql", ".sh", ".ps1",
    ".yaml", ".yml", ".toml", ".ini", ".md", ".mdx", ".rst", ".txt",
    ".html", ".css", ".scss", ".json", ".xml", ".gradle", ".dart",
}
_EXCLUDED_PARTS = {
    ".git", "node_modules", "vendor", "dist", "build", "coverage",
    "__pycache__", ".venv", "venv", "target", "bin", "obj",
}
_SENSITIVE_NAMES = {
    ".env", ".env.local", ".env.production", "id_rsa", "id_ed25519",
    "credentials", "secrets", "secret", "token", "authorized_keys",
}
_MAX_FILE_BYTES = 256_000


class GitHubSourceError(RuntimeError):
    """Raised when GitHub source acquisition cannot safely complete."""


class GitHubSourceCollector:
    """Collect text files from explicitly allow-listed repositories, read-only."""

    def __init__(
        self,
        index: KnowledgeIndex,
        allowed_repositories: set[str],
        token: str = "",
        client: httpx.Client | None = None,
        max_files: int = 200,
        max_file_bytes: int = _MAX_FILE_BYTES,
    ):
        self.index = index
        self.allowed_repositories = {name.lower() for name in allowed_repositories}
        self.token = token
        self.client = client or httpx.Client(
            base_url="https://api.github.com",
            timeout=httpx.Timeout(20.0, connect=5.0),
            follow_redirects=False,
            headers={"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"},
        )
        self.max_files = max(1, min(max_files, 500))
        self.max_file_bytes = max(1, min(max_file_bytes, _MAX_FILE_BYTES))

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.token}"} if self.token else {}

    def _request(self, path: str) -> httpx.Response:
        response = self.client.get(path, headers=self._headers())
        if response.status_code == 404:
            raise GitHubSourceError("Repository or source object was not found, or access was not granted.")
        if response.status_code in (401, 403, 429):
            if response.headers.get("X-RateLimit-Remaining") == "0" or response.status_code == 429:
                raise GitHubSourceError("GitHub API rate limit reached. Retry after the rate-limit reset.")
            raise GitHubSourceError("GitHub denied access. Check token permissions and API rate limits.")
        response.raise_for_status()
        return response

    def _get_json(self, path: str) -> dict[str, Any]:
        payload = self._request(path).json()
        if not isinstance(payload, dict):
            raise GitHubSourceError("GitHub returned an unexpected response.")
        return payload

    def _get_list(self, path: str) -> list[dict[str, Any]]:
        payload = self._request(path).json()
        if not isinstance(payload, list) or any(not isinstance(item, dict) for item in payload):
            raise GitHubSourceError("GitHub returned an unexpected collection response.")
        return payload

    def _validate_repository(self, repository: str) -> None:
        if not _REPOSITORY_RE.fullmatch(repository):
            raise GitHubSourceError("Repository must use owner/name format.")
        if repository.lower() not in self.allowed_repositories:
            raise GitHubSourceError("Repository is not allow-listed. Explicitly authorize it before indexing.")

    @staticmethod
    def _is_indexable(path: str) -> bool:
        candidate = PurePosixPath(path)
        lowered_parts = {part.lower() for part in candidate.parts}
        name = candidate.name.lower()
        if lowered_parts & _EXCLUDED_PARTS or name in _SENSITIVE_NAMES:
            return False
        if name.startswith(".env") or name.endswith((".pem", ".key", ".p12", ".pfx")):
            return False
        return candidate.suffix.lower() in _ALLOWED_SUFFIXES

    def discover_refs(self, repository: str, commit_limit: int = 20) -> dict[str, Any]:
        """Return bounded branch, tag and recent-commit metadata without indexing blobs."""
        self._validate_repository(repository)
        bounded_commit_limit = max(1, min(commit_limit, 50))
        repo_data = self._get_json(f"/repos/{repository}")
        default_branch = repo_data.get("default_branch")
        if not isinstance(default_branch, str) or not default_branch:
            raise GitHubSourceError("Repository metadata does not include a default branch.")

        branches = self._get_list(f"/repos/{repository}/branches?per_page=100&page=1")
        tags = self._get_list(f"/repos/{repository}/tags?per_page=100&page=1")
        commits = self._get_list(
            f"/repos/{repository}/commits?per_page={bounded_commit_limit}&page=1"
        )
        return {
            "repository": repository,
            "default_branch": default_branch,
            "branches": [
                {"name": item.get("name"), "commit_sha": (item.get("commit") or {}).get("sha")}
                for item in branches
                if isinstance(item.get("name"), str)
                and isinstance((item.get("commit") or {}).get("sha"), str)
            ],
            "tags": [
                {"name": item.get("name"), "commit_sha": (item.get("commit") or {}).get("sha")}
                for item in tags
                if isinstance(item.get("name"), str)
                and isinstance((item.get("commit") or {}).get("sha"), str)
            ],
            "recent_commits": [
                {
                    "sha": item.get("sha"),
                    "html_url": item.get("html_url"),
                    "message": ((item.get("commit") or {}).get("message") or "").splitlines()[0][:200],
                    "committed_at": (((item.get("commit") or {}).get("committer") or {}).get("date")),
                }
                for item in commits
                if isinstance(item.get("sha"), str)
            ],
            "commit_limit": bounded_commit_limit,
            "history_complete": False,
            "note": "Metadata preview only; this endpoint does not fetch historical file contents or index commits.",
        }

    def collect(self, repository: str) -> dict[str, int | str]:
        self._validate_repository(repository)
        repo_data = self._get_json(f"/repos/{repository}")
        default_branch = repo_data.get("default_branch")
        if not isinstance(default_branch, str) or not default_branch:
            raise GitHubSourceError("Repository metadata does not include a default branch.")

        commit_data = self._get_json(f"/repos/{repository}/commits/{default_branch}")
        revision = commit_data.get("sha")
        tree_sha = (commit_data.get("commit") or {}).get("tree", {}).get("sha")
        if not isinstance(revision, str) or not isinstance(tree_sha, str):
            raise GitHubSourceError("Could not resolve the repository branch to an immutable commit.")

        tree_data = self._get_json(f"/repos/{repository}/git/trees/{tree_sha}?recursive=1")
        if tree_data.get("truncated"):
            raise GitHubSourceError("Repository tree is too large for a safe complete scan; split indexing into subtrees.")
        entries = tree_data.get("tree")
        if not isinstance(entries, list):
            raise GitHubSourceError("GitHub returned an invalid repository tree.")

        license_id = (repo_data.get("license") or {}).get("spdx_id")
        indexed_files = skipped_files = chunks = 0
        for entry in entries:
            if entry.get("type") != "blob":
                continue
            path = entry.get("path")
            size = entry.get("size")
            blob_sha = entry.get("sha")
            if not isinstance(path, str) or not isinstance(size, int) or not isinstance(blob_sha, str):
                skipped_files += 1
                continue
            if not self._is_indexable(path) or size > self.max_file_bytes:
                skipped_files += 1
                continue
            if indexed_files >= self.max_files:
                skipped_files += 1
                continue

            blob = self._get_json(f"/repos/{repository}/git/blobs/{blob_sha}")
            if blob.get("encoding") != "base64" or not isinstance(blob.get("content"), str):
                skipped_files += 1
                continue
            try:
                raw = base64.b64decode(blob["content"], validate=False)
                content = raw.decode("utf-8")
            except (binascii.Error, UnicodeDecodeError):
                skipped_files += 1
                continue
            if len(raw) > self.max_file_bytes or "\x00" in content:
                skipped_files += 1
                continue

            document = SourceDocument(
                repository=repository,
                revision=revision,
                path=path,
                content=content,
                source_uri=f"https://github.com/{repository}/blob/{revision}/{path}",
                license_id=license_id if isinstance(license_id, str) else None,
                retrieved_at=datetime.now(timezone.utc),
            )
            chunks += self.index.ingest(document)
            indexed_files += 1

        return {
            "repository": repository,
            "revision": revision,
            "indexed_files": indexed_files,
            "skipped_files": skipped_files,
            "chunks": chunks,
        }

    def close(self) -> None:
        self.client.close()
