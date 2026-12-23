import base64
import hashlib
import json
import unittest
from unittest.mock import patch

from app.integrations.github_readonly import (
    GitHubReadError,
    GitHubReadOnlyConnector,
)

COMMIT = "a" * 40
BLOB = "b" * 40


class FakeResponse:
    def __init__(self, payload):
        self.raw = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, limit=-1):
        return self.raw[:limit]


class GitHubReadOnlyConnectorTests(unittest.TestCase):
    def setUp(self):
        self.connector = GitHubReadOnlyConnector(
            "example/project",
            allowed_paths={"docs/knowledge/index.md"},
        )

    @patch("app.integrations.github_readonly.urllib.request.urlopen")
    def test_resolves_full_commit_sha(self, urlopen):
        urlopen.return_value = FakeResponse({"sha": COMMIT})
        self.assertEqual(self.connector.resolve_commit("main"), COMMIT)
        request = urlopen.call_args.args[0]
        self.assertIn("/commits/main", request.full_url)
        self.assertEqual(request.get_method(), "GET")

    @patch("app.integrations.github_readonly.urllib.request.urlopen")
    def test_fetches_file_pinned_to_commit_and_hashes_content(self, urlopen):
        raw = b"# Approved knowledge\n"
        urlopen.return_value = FakeResponse({
            "type": "file",
            "size": len(raw),
            "encoding": "base64",
            "content": base64.b64encode(raw).decode(),
            "sha": BLOB,
        })
        document = self.connector.fetch_file("docs/knowledge/index.md", COMMIT)
        self.assertEqual(document.content, raw.decode())
        self.assertEqual(document.source_commit, COMMIT)
        self.assertEqual(document.blob_sha, BLOB)
        self.assertEqual(document.content_sha256, hashlib.sha256(raw).hexdigest())
        self.assertIn(COMMIT, document.source_url)

    def test_rejects_paths_outside_allowlist(self):
        with self.assertRaises(ValueError):
            self.connector.fetch_file("README.md", COMMIT)

    def test_rejects_non_commit_reference_for_file_fetch(self):
        with self.assertRaises(ValueError):
            self.connector.fetch_file("docs/knowledge/index.md", "main")

    @patch("app.integrations.github_readonly.urllib.request.urlopen")
    def test_rejects_oversized_file_metadata(self, urlopen):
        urlopen.return_value = FakeResponse({
            "type": "file", "size": 999999, "encoding": "base64",
            "content": "", "sha": BLOB,
        })
        with self.assertRaises(GitHubReadError):
            self.connector.fetch_file("docs/knowledge/index.md", COMMIT)


if __name__ == "__main__":
    unittest.main()
