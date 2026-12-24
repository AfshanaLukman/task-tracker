import pytest
from fastapi.testclient import TestClient
import review.review_me as review_app

client = TestClient(review_app.app)


@pytest.fixture(autouse=True)
def reset_tasks():
    review_app.tasks[:] = [
        review_app.Task(id=1, title="Learn Python")
    ]


# Test 1: Existing task returns 200
def test_get_existing_task():
    response = client.get("/tasks/1")
    assert response.status_code == 200


# Test 2: Missing task returns 404
def test_get_missing_task():
    response = client.get("/tasks/99")
    assert response.status_code == 404


# Test 3: Empty title returns 422
def test_empty_title():
    response = client.post(
        "/tasks",
        json={"id": 2, "title": ""}
    )
    assert response.status_code == 422


# Test 4: Title longer than 100 characters returns 422
def test_long_title():
    response = client.post(
        "/tasks",
        json={"id": 2, "title": "A" * 101}
    )
    assert response.status_code == 422


# Test 5: ID 0 returns 422
def test_invalid_id():
    response = client.post(
        "/tasks",
        json={"id": 0, "title": "Test task"}
    )
    assert response.status_code == 422


# Test 6: Duplicate task ID returns 400
def test_duplicate_task_id():
    response = client.post(
        "/tasks",
        json={"id": 1, "title": "Duplicate task"}
    )
    assert response.status_code == 400


# Test 7: Missing task during deletion returns 404
def test_delete_missing_task():
    response = client.delete("/tasks/99")
    assert response.status_code == 404


# Test 8: Correct API key in header returns 200
def test_summary_correct_api_key(monkeypatch):
    monkeypatch.setattr(review_app, "API_KEY", "test-secret")

    response = client.get(
        "/summary",
        headers={"X-API-Key": "test-secret"}
    )
    assert response.status_code == 200


# Test 9: Wrong API key returns 401
def test_summary_wrong_api_key(monkeypatch):
    monkeypatch.setattr(review_app, "API_KEY", "test-secret")

    response = client.get(
        "/summary",
        headers={"X-API-Key": "wrong-key"}
    )
    assert response.status_code == 401


# Test 10: Missing API key returns 401
def test_summary_missing_api_key(monkeypatch):
    monkeypatch.setattr(review_app, "API_KEY", "test-secret")

    response = client.get("/summary")
    assert response.status_code == 401


# Test 11: API key in URL is not accepted
def test_summary_query_key_not_accepted(monkeypatch):
    monkeypatch.setattr(review_app, "API_KEY", "test-secret")

    response = client.get("/summary?key=test-secret")
    assert response.status_code == 401