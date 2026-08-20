import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Task API is running"

def test_create_task():
    response = client.post(
        "/tasks",
        json={"title": "Test Task", "description": "This is a test", "priority": "high"}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"
    assert response.json()["completed"] == False

def test_get_tasks():
    # Create a task first
    client.post("/tasks", json={"title": "Task 1"})
    
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_task_by_id():
    # Create a task
    create_response = client.post("/tasks", json={"title": "Single Task"})
    task_id = create_response.json()["id"]
    
    # Get it
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Single Task"

def test_update_task():
    # Create a task
    create_response = client.post("/tasks", json={"title": "Original"})
    task_id = create_response.json()["id"]
    
    # Update it
    response = client.put(f"/tasks/{task_id}", json={"title": "Updated", "completed": True})
    assert response.status_code == 200
    assert response.json()["title"] == "Updated"
    assert response.json()["completed"] == True

def test_delete_task():
    # Create a task
    create_response = client.post("/tasks", json={"title": "To Delete"})
    task_id = create_response.json()["id"]
    
    # Delete it
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    
    # Verify it's gone
    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404

def test_task_not_found():
    response = client.get("/tasks/9999")
    assert response.status_code == 404

# Run tests with: pytest test_api.py -v
