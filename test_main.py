
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# Test 1: Health check returns 200
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# Test 2: Get all tasks returns a list
def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


# Test 3: Get task with ID 1
def test_get_task_by_id():
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Learn Python",
        "done": True
    }


# Test 4: Non-existing task returns 404
def test_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


# Test 5: Create a new task returns 201
def test_create_task():
    new_task = {
        "id": 4,
        "title": "Learn Pytest",
        "done": False
    }

    response = client.post("/tasks", json=new_task)

    assert response.status_code == 201
    assert response.json() == new_task
