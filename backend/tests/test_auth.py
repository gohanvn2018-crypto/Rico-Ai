def register(client, email="rico@example.com"):
    return client.post("/api/v1/auth/register", json={"email": email, "password": "correct-horse-battery-12", "display_name": "Rico"})


def test_register_login_and_current_user(client):
    response = register(client)
    assert response.status_code == 201
    payload = response.json()
    assert payload["user"]["email"] == "rico@example.com"
    assert "password_hash" not in payload["user"]
    token = payload["access_token"]
    me = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["id"] == payload["user"]["id"]
    login = client.post("/api/v1/auth/login", json={"email": "RICO@example.com", "password": "correct-horse-battery-12"})
    assert login.status_code == 200


def test_logout_revokes_existing_access_token(client):
    token = register(client).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    assert client.post("/api/v1/auth/logout", headers=headers).status_code == 204
    assert client.get("/api/v1/auth/me", headers=headers).status_code == 401


def test_duplicate_registration_and_invalid_login(client):
    assert register(client).status_code == 201
    assert register(client).status_code == 409
    response = client.post("/api/v1/auth/login", json={"email": "rico@example.com", "password": "incorrect-password"})
    assert response.status_code == 401


def test_authentication_requires_bearer_token(client):
    assert client.get("/api/v1/auth/me").status_code == 401
