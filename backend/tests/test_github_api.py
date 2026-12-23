from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_github_indexing_requires_knowledge_api_key():
    response = client.post("/api/v1/github/repositories/acme/demo/index")
    assert response.status_code == 503
    assert "RICO_KNOWLEDGE_API_KEY" in response.json()["detail"]
