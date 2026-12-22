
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

    #Test 6: Empty title should return 422
def test_create_task_empty_title():
    response = client.post(
        "/tasks",
        json={"id": 5, "title": "", "done": False}
    )
    assert response.status_code == 422

    #Test 7: Title longer than 100 characters should return 422
def test_create_task_long_title():
    response = client.post(
        "/tasks",
        json={"id": 6, "title": "A" * 101, "done": False}
    )
    assert response.status_code == 422

    #Test 8: ID zero should return 422
def test_create_task_zero_id():
    response = client.post(
        "/tasks",
        json={"id": 0, "title": "Valid Task", "done": False}
    )
    assert response.status_code == 422