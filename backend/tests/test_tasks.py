import pytest


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Frontend!"}


def test_list_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={"text": "Write tests", "status": "pending"},
    )

    assert response.status_code == 200

    task = response.json()
    assert task["id"] is not None
    assert task["text"] == "Write tests"
    assert task["status"] == "pending"


def test_create_task_defaults_to_pending(client):
    response = client.post("/tasks", json={"text": "Default status"})

    assert response.status_code == 200
    assert response.json()["status"] == "pending"


@pytest.mark.parametrize("text", ["", "   "])
def test_rejects_empty_text(client, text):
    response = client.post("/tasks", json={"text": text})

    assert response.status_code == 422


def test_rejects_invalid_status(client):
    response = client.post(
        "/tasks",
        json={"text": "Invalid status", "status": "unknown"},
    )

    assert response.status_code == 422


def test_update_task(client):
    created = client.post(
        "/tasks",
        json={"text": "Original text", "status": "pending"},
    ).json()

    response = client.put(
        f"/tasks/{created['id']}",
        json={
            "id": created["id"],
            "text": "Updated text",
            "status": "doing",
        },
    )

    assert response.status_code == 200
    assert response.json()["text"] == "Updated text"
    assert response.json()["status"] == "doing"


def test_update_missing_task(client):
    response = client.put(
        "/tasks/999999",
        json={"id": 999999, "text": "Missing", "status": "pending"},
    )

    assert response.status_code == 404


def test_delete_task(client):
    created = client.post(
        "/tasks",
        json={"text": "Delete me", "status": "pending"},
    ).json()

    response = client.delete(f"/tasks/{created['id']}")
    assert response.status_code == 200

    tasks = client.get("/tasks").json()
    assert all(task["id"] != created["id"] for task in tasks)


def test_delete_missing_task(client):
    response = client.delete("/tasks/999999")
    assert response.status_code == 404