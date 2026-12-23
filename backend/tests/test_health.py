from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_readiness_endpoint_is_explicit_about_scope() -> None:
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json()["checks"] == "application-only"


def test_system_status_endpoint() -> None:
    response = client.get("/api/v1/system/status")
    assert response.status_code == 200
    assert response.json()["implementation_status"] == "foundation"
