import base64

import httpx
import pytest

from app.github.collector import GitHubSourceCollector, GitHubSourceError
from app.knowledge.service import KnowledgeIndex
from app.knowledge.store import SQLiteKnowledgeStore


def make_client():
    def handler(request: httpx.Request) -> httpx.Response:
        path = request.url.path
        if path == "/repos/acme/demo":
            return httpx.Response(200, json={"default_branch": "main", "license": {"spdx_id": "MIT"}})
        if path == "/repos/acme/demo/commits/main":
            return httpx.Response(200, json={"sha": "deadbeef", "commit": {"tree": {"sha": "tree123"}}})
        if path == "/repos/acme/demo/git/trees/tree123":
            return httpx.Response(200, json={"truncated": False, "tree": [
                {"type": "blob", "path": "src/app.py", "size": 17, "sha": "blob1"},
                {"type": "blob", "path": ".env", "size": 12, "sha": "secret"},
                {"type": "blob", "path": "assets/logo.png", "size": 12, "sha": "binary"},
            ]})
        if path == "/repos/acme/demo/git/blobs/blob1":
            return httpx.Response(200, json={
                "encoding": "base64",
                "content": base64.b64encode(b"def hello():\\n    pass\\n").decode(),
            })
        if path == "/repos/acme/demo/branches":
            return httpx.Response(200, json=[{"name": "main", "commit": {"sha": "deadbeef"}}])
        if path == "/repos/acme/demo/tags":
            return httpx.Response(200, json=[{"name": "v1.0.0", "commit": {"sha": "tagsha"}}])
        if path == "/repos/acme/demo/commits":
            return httpx.Response(200, json=[{
                "sha": "deadbeef",
                "html_url": "https://github.com/acme/demo/commit/deadbeef",
                "commit": {"message": "Initial commit\\nmore detail", "committer": {"date": "2026-12-23T00:00:00Z"}},
            }])
        raise AssertionError(f"Unexpected request: {request.url}")

    return httpx.Client(base_url="https://api.github.com", transport=httpx.MockTransport(handler))


def test_collects_allowlisted_text_source_with_commit_provenance(tmp_path):
    index = KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3")))
    collector = GitHubSourceCollector(index, {"acme/demo"}, client=make_client())
    result = collector.collect("acme/demo")
    assert result == {
        "repository": "acme/demo", "revision": "deadbeef",
        "indexed_files": 1, "skipped_files": 2, "chunks": 1,
    }
    hit = index.search("hello")[0]
    assert hit.revision == "deadbeef"
    assert hit.path == "src/app.py"
    assert hit.license_id == "MIT"


def test_discovers_bounded_branch_tag_and_commit_metadata(tmp_path):
    collector = GitHubSourceCollector(
        KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3"))),
        {"acme/demo"}, client=make_client(),
    )
    result = collector.discover_refs("acme/demo", commit_limit=500)
    assert result["default_branch"] == "main"
    assert result["branches"] == [{"name": "main", "commit_sha": "deadbeef"}]
    assert result["tags"] == [{"name": "v1.0.0", "commit_sha": "tagsha"}]
    assert len(result["recent_commits"]) == 1
    assert result["recent_commits"][0]["message"] == "Initial commit"
    assert result["commit_limit"] == 50
    assert result["history_complete"] is False


def test_rejects_repository_not_explicitly_allowlisted(tmp_path):
    collector = GitHubSourceCollector(
        KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3"))),
        set(), client=make_client(),
    )
    with pytest.raises(GitHubSourceError, match="allow-listed"):
        collector.collect("acme/demo")


def test_rejects_truncated_tree(tmp_path):
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/repos/acme/demo":
            return httpx.Response(200, json={"default_branch": "main"})
        if request.url.path == "/repos/acme/demo/commits/main":
            return httpx.Response(200, json={"sha": "sha1", "commit": {"tree": {"sha": "tree1"}}})
        return httpx.Response(200, json={"truncated": True, "tree": []})

    client = httpx.Client(base_url="https://api.github.com", transport=httpx.MockTransport(handler))
    collector = GitHubSourceCollector(
        KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3"))),
        {"acme/demo"}, client=client,
    )
    with pytest.raises(GitHubSourceError, match="too large"):
        collector.collect("acme/demo")


def test_rejects_invalid_repository_format(tmp_path):
    collector = GitHubSourceCollector(
        KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3"))),
        {"acme/demo"}, client=make_client(),
    )
    with pytest.raises(GitHubSourceError, match="owner/name"):
        collector.collect("../demo")


def test_reports_rate_limit_without_retrying_unsafely(tmp_path):
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(403, headers={"X-RateLimit-Remaining": "0"})
    client = httpx.Client(base_url="https://api.github.com", transport=httpx.MockTransport(handler))
    collector = GitHubSourceCollector(
        KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3"))),
        {"acme/demo"}, client=client,
    )
    with pytest.raises(GitHubSourceError, match="rate limit"):
        collector.discover_refs("acme/demo")
