def create_user(client, email):
    response = client.post("/api/v1/auth/register", json={"email": email, "password": "correct-horse-battery-12"})
    assert response.status_code == 201
    return response.json()["access_token"]


def test_workspace_and_project_lifecycle(client):
    token = create_user(client, "owner@example.com")
    headers = {"Authorization": f"Bearer {token}"}
    workspace_response = client.post("/api/v1/workspaces", headers=headers, json={"name": "Rico Workspace", "description": "Core project space"})
    assert workspace_response.status_code == 201
    workspace = workspace_response.json()
    assert client.get("/api/v1/workspaces", headers=headers).json()[0]["id"] == workspace["id"]
    project_response = client.post(f"/api/v1/workspaces/{workspace['id']}/projects", headers=headers, json={"name": "Rico Audio"})
    assert project_response.status_code == 201
    project = project_response.json()
    assert project["workspace_id"] == workspace["id"]
    assert client.get(f"/api/v1/projects/{project['id']}", headers=headers).status_code == 200
    assert client.patch(f"/api/v1/projects/{project['id']}", headers=headers, json={"status": "paused"}).json()["status"] == "paused"


def test_workspace_data_is_not_visible_to_another_user(client):
    owner_token = create_user(client, "owner2@example.com")
    other_token = create_user(client, "other@example.com")
    owner_headers = {"Authorization": f"Bearer {owner_token}"}
    other_headers = {"Authorization": f"Bearer {other_token}"}
    workspace = client.post("/api/v1/workspaces", headers=owner_headers, json={"name": "Private"}).json()
    response = client.get(f"/api/v1/workspaces/{workspace['id']}", headers=other_headers)
    assert response.status_code == 404


def test_workspace_and_project_names_cannot_be_blank(client):
    token = create_user(client, "blank-check@example.com")
    headers = {"Authorization": f"Bearer {token}"}
    assert client.post("/api/v1/workspaces", headers=headers, json={"name": "   "}).status_code == 422
    workspace = client.post("/api/v1/workspaces", headers=headers, json={"name": "Valid"}).json()
    response = client.post(f"/api/v1/workspaces/{workspace['id']}/projects", headers=headers, json={"name": "   "})
    assert response.status_code == 422



def test_patch_rejects_null_required_fields_but_can_clear_description(client):
    token = create_user(client, "null-check@example.com")
    headers = {"Authorization": f"Bearer {token}"}
    workspace = client.post("/api/v1/workspaces", headers=headers, json={"name": "Workspace", "description": "temporary"}).json()
    assert client.patch(f"/api/v1/workspaces/{workspace['id']}", headers=headers, json={"name": None}).status_code == 422
    cleared = client.patch(f"/api/v1/workspaces/{workspace['id']}", headers=headers, json={"description": None})
    assert cleared.status_code == 200
    assert cleared.json()["description"] is None
    project = client.post(f"/api/v1/workspaces/{workspace['id']}/projects", headers=headers, json={"name": "Project"}).json()
    assert client.patch(f"/api/v1/projects/{project['id']}", headers=headers, json={"status": None}).status_code == 422
