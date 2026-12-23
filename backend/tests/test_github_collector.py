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
            return httpx.Response(200, json={
                "default_branch": "main",
                "license": {"spdx_id": "MIT"},
            })
        if path == "/repos/acme/demo/commits/main":
            return httpx.Response(200, json={
                "sha": "deadbeef",
                "commit": {"tree": {"sha": "tree123"}},
            })
        if path == "/repos/acme/demo/git/trees/tree123":
            return httpx.Response(200, json={"truncated": False, "tree": [
                {"type": "blob", "path": "src/app.py", "size": 17, "sha": "blob1"},
                {"type": "blob", "path": ".env", "size": 12, "sha": "secret"},
                {"type": "blob", "path": "assets/logo.png", "size": 12, "sha": "binary"},
            ]})
        if path == "/repos/acme/demo/git/blobs/blob1":
            return httpx.Response(200, json={
                "encoding": "base64",
                "content": base64.b64encode(b"def hello():\n    pass\n").decode(),
            })
        raise AssertionError(f"Unexpected request: {request.url}")

    return httpx.Client(base_url="https://api.github.com", transport=httpx.MockTransport(handler))


def test_collects_allowlisted_text_source_with_commit_provenance(tmp_path):
    index = KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "index.sqlite3")))
    collector = GitHubSourceCollector(
        index, {"acme/demo"}, client=make_client()
    )
    result = collector.collect("acme/demo")
    assert result == {
        "repository": "acme/demo",
        "revision": "deadbeef",
        "indexed_files": 1,
        "skipped_files": 2,
        "chunks": 1,
    }
    hit = index.search("hello")[0]
    assert hit.revision == "deadbeef"
    assert hit.path == "src/app.py"
    assert hit.license_id == "MIT"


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
