def test_create_task(client):
    response = client.post("/tasks/", json={"title": "Test Task", "description": "Test Desc"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Desc"


def test_get_tasks(client):
    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
