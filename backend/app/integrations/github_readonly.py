"""Minimal, read-only GitHub content ingestion with commit-pinned provenance.

This module uses only the Python standard library. It never writes to GitHub.
"""
from __future__ import annotations

import base64
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Iterable


DEFAULT_ALLOWED_PATHS = frozenset({
    "README.md",
    "docs/ROADMAP.md",
    "docs/knowledge/index.md",
    "docs/knowledge/schemas/knowledge-record.schema.json",
    "docs/knowledge/projects/rico-ai/PROJECT_OVERVIEW.md",
    "docs/architecture/REAL_TIME_CONTEXT_KNOWLEDGE.md",
    "docs/security/SECURITY.md",
})
_SHA_RE = re.compile(r"^[0-9a-f]{40}$")
_REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


class GitHubReadError(RuntimeError):
    """Raised when GitHub data cannot be safely retrieved or decoded."""


@dataclass(frozen=True)
class ImportedDocument:
    path: str
    content: str
    source_url: str
    source_commit: str
    blob_sha: str
    retrieved_at: str
    content_sha256: str


@dataclass(frozen=True)
class RepositorySnapshot:
    repository: str
    commit_sha: str
    retrieved_at: str
    documents: tuple[ImportedDocument, ...]


class GitHubReadOnlyConnector:
    """Fetch only explicitly allowlisted public repository files."""

    def __init__(
        self,
        repository: str,
        *,
        allowed_paths: Iterable[str] = DEFAULT_ALLOWED_PATHS,
        max_file_bytes: int = 512_000,
        timeout_seconds: float = 10.0,
        token: str | None = None,
    ) -> None:
        if not _REPO_RE.fullmatch(repository):
            raise ValueError("repository must use owner/name format")
        if max_file_bytes <= 0 or timeout_seconds <= 0:
            raise ValueError("limits must be positive")
        paths = frozenset(allowed_paths)
        if not paths or any(not self._valid_path(path) for path in paths):
            raise ValueError("allowed_paths must contain safe repository-relative paths")
        self.repository = repository
        self.allowed_paths = paths
        self.max_file_bytes = max_file_bytes
        self.timeout_seconds = timeout_seconds
        self.token = token

    @staticmethod
    def _valid_path(path: str) -> bool:
        if not isinstance(path, str) or not path or path.startswith("/"):
            return False
        parts = path.split("/")
        return all(part not in {"", ".", ".."} for part in parts) and "\\" not in path

    def _get_json(self, endpoint: str) -> dict[str, Any]:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Rico-AI-ReadOnly-Connector",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(
            f"https://api.github.com{endpoint}", headers=headers, method="GET"
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                raw = response.read(self.max_file_bytes * 2 + 1)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise GitHubReadError("GitHub request failed") from exc
        if len(raw) > self.max_file_bytes * 2:
            raise GitHubReadError("GitHub response exceeded the configured limit")
        try:
            value = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise GitHubReadError("GitHub returned invalid JSON") from exc
        if not isinstance(value, dict):
            raise GitHubReadError("GitHub returned an unexpected response")
        return value

    def resolve_commit(self, ref: str = "main") -> str:
        if not ref or ref.startswith("-") or ".." in ref:
            raise ValueError("invalid Git reference")
        encoded_ref = urllib.parse.quote(ref, safe="")
        payload = self._get_json(
            f"/repos/{self.repository}/commits/{encoded_ref}"
        )
        sha = payload.get("sha")
        if not isinstance(sha, str) or not _SHA_RE.fullmatch(sha):
            raise GitHubReadError("GitHub did not return a valid commit SHA")
        return sha

    def fetch_file(self, path: str, commit_sha: str) -> ImportedDocument:
        if path not in self.allowed_paths:
            raise ValueError("path is not in the configured allowlist")
        if not _SHA_RE.fullmatch(commit_sha):
            raise ValueError("content must be pinned to a full commit SHA")
        encoded_path = urllib.parse.quote(path, safe="/")
        payload = self._get_json(
            f"/repos/{self.repository}/contents/{encoded_path}?ref={commit_sha}"
        )
        if payload.get("type") != "file":
            raise GitHubReadError("allowlisted path is not a regular file")
        size = payload.get("size")
        content = payload.get("content")
        if not isinstance(size, int) or size < 0 or size > self.max_file_bytes:
            raise GitHubReadError("file size is invalid or exceeds the configured limit")
        if not isinstance(content, str) or payload.get("encoding") != "base64":
            raise GitHubReadError("GitHub did not return base64 file content")
        try:
            raw = base64.b64decode(content, validate=False)
            text = raw.decode("utf-8")
        except (ValueError, UnicodeDecodeError) as exc:
            raise GitHubReadError("file content is not valid UTF-8 base64") from exc
        if len(raw) != size or len(raw) > self.max_file_bytes:
            raise GitHubReadError("decoded file size does not match GitHub metadata")
        blob_sha = payload.get("sha")
        if not isinstance(blob_sha, str) or not _SHA_RE.fullmatch(blob_sha):
            raise GitHubReadError("GitHub did not return a valid blob SHA")
        import hashlib
        retrieved_at = datetime.now(timezone.utc).isoformat()
        return ImportedDocument(
            path=path,
            content=text,
            source_url=f"https://github.com/{self.repository}/blob/{commit_sha}/{path}",
            source_commit=commit_sha,
            blob_sha=blob_sha,
            retrieved_at=retrieved_at,
            content_sha256=hashlib.sha256(raw).hexdigest(),
        )

    def fetch_snapshot(
        self, ref: str = "main", paths: Iterable[str] | None = None
    ) -> RepositorySnapshot:
        commit_sha = self.resolve_commit(ref)
        selected = tuple(sorted(self.allowed_paths if paths is None else set(paths)))
        if not selected:
            raise ValueError("at least one path must be requested")
        if any(path not in self.allowed_paths for path in selected):
            raise ValueError("requested paths must all be allowlisted")
        retrieved_at = datetime.now(timezone.utc).isoformat()
        documents = tuple(self.fetch_file(path, commit_sha) for path in selected)
        return RepositorySnapshot(
            repository=self.repository,
            commit_sha=commit_sha,
            retrieved_at=retrieved_at,
            documents=documents,
        )
