"""
Tests for Task Management API

Demonstrates testing patterns for API endpoints including:
- Success cases
- Validation errors
- Not found errors
- Edge cases
"""

import pytest
from fastapi.testclient import TestClient
from datetime import datetime, timedelta
import sys
from pathlib import Path

# Add parent directory to path to import the app
sys.path.insert(0, str(Path(__file__).parent.parent))

from api.tasks import app, task_store


@pytest.fixture(autouse=True)
def reset_task_store():
    """Reset task store before each test"""
    task_store.tasks.clear()
    task_store.next_id = 1
    yield


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


class TestHealthCheck:
    """Test health check endpoint"""

    def test_root_endpoint(self, client):
        """Test health check returns ok status"""
        response = client.get("/")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "service" in data
        assert "version" in data


class TestCreateTask:
    """Test task creation endpoint"""

    def test_create_task_success(self, client):
        """Test successful task creation with all fields"""
        future_date = (datetime.now() + timedelta(days=7)).isoformat()

        response = client.post("/api/tasks", json={
            "title": "Test Task",
            "description": "Test description",
            "priority": "high",
            "due_date": future_date
        })

        assert response.status_code == 201
        data = response.json()
        assert data["id"] == 1
        assert data["title"] == "Test Task"
        assert data["description"] == "Test description"
        assert data["priority"] == "high"
        assert data["completed"] is False
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_task_minimal(self, client):
        """Test task creation with only required fields"""
        response = client.post("/api/tasks", json={
            "title": "Minimal Task"
        })

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Minimal Task"
        assert data["priority"] == "medium"  # default value
        assert data["description"] is None

    def test_create_task_empty_title(self, client):
        """Test that empty title is rejected"""
        response = client.post("/api/tasks", json={
            "title": ""
        })

        assert response.status_code == 422  # Validation error

    def test_create_task_title_too_long(self, client):
        """Test that title exceeding max length is rejected"""
        response = client.post("/api/tasks", json={
            "title": "a" * 201  # Max is 200
        })

        assert response.status_code == 422

    def test_create_task_invalid_priority(self, client):
        """Test that invalid priority is rejected"""
        response = client.post("/api/tasks", json={
            "title": "Test Task",
            "priority": "urgent"  # Not in enum
        })

        assert response.status_code == 422

    def test_create_task_past_due_date(self, client):
        """Test that past due date is rejected"""
        past_date = (datetime.now() - timedelta(days=1)).isoformat()

        response = client.post("/api/tasks", json={
            "title": "Test Task",
            "due_date": past_date
        })

        assert response.status_code == 422


class TestListTasks:
    """Test task listing endpoint"""

    def test_list_tasks_empty(self, client):
        """Test listing tasks when none exist"""
        response = client.get("/api/tasks")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0

    def test_list_tasks_with_data(self, client):
        """Test listing tasks when some exist"""
        # Create multiple tasks
        client.post("/api/tasks", json={"title": "Task 1"})
        client.post("/api/tasks", json={"title": "Task 2", "priority": "high"})
        client.post("/api/tasks", json={"title": "Task 3", "priority": "low"})

        response = client.get("/api/tasks")

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        assert data[0]["title"] == "Task 1"
        assert data[1]["title"] == "Task 2"
        assert data[2]["title"] == "Task 3"

    def test_list_tasks_with_priority_filter(self, client):
        """Test filtering tasks by priority"""
        client.post("/api/tasks", json={"title": "High Priority", "priority": "high"})
        client.post("/api/tasks", json={"title": "Low Priority", "priority": "low"})
        client.post("/api/tasks", json={"title": "Medium Priority"})

        response = client.get("/api/tasks?priority=high")

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["priority"] == "high"

    def test_list_tasks_with_pagination(self, client):
        """Test pagination parameters"""
        # Create 5 tasks
        for i in range(5):
            client.post("/api/tasks", json={"title": f"Task {i+1}"})

        # Get first 2
        response = client.get("/api/tasks?skip=0&limit=2")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]["title"] == "Task 1"

        # Get next 2
        response = client.get("/api/tasks?skip=2&limit=2")
        data = response.json()
        assert len(data) == 2
        assert data[0]["title"] == "Task 3"


class TestGetTask:
    """Test get single task endpoint"""

    def test_get_task_success(self, client):
        """Test getting an existing task"""
        # Create task
        create_response = client.post("/api/tasks", json={"title": "Get Me"})
        task_id = create_response.json()["id"]

        # Get task
        response = client.get(f"/api/tasks/{task_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == "Get Me"

    def test_get_task_not_found(self, client):
        """Test getting non-existent task returns 404"""
        response = client.get("/api/tasks/999")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"]["code"] == "NOT_FOUND"


class TestUpdateTask:
    """Test task update endpoint"""

    def test_update_task_success(self, client):
        """Test updating an existing task"""
        # Create task
        create_response = client.post("/api/tasks", json={
            "title": "Original Title",
            "priority": "low"
        })
        task_id = create_response.json()["id"]

        # Update task
        response = client.put(f"/api/tasks/{task_id}", json={
            "title": "Updated Title",
            "priority": "high",
            "description": "New description"
        })

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["priority"] == "high"
        assert data["description"] == "New description"

    def test_update_task_partial(self, client):
        """Test partial update (only some fields)"""
        # Create task
        create_response = client.post("/api/tasks", json={
            "title": "Original",
            "description": "Original description"
        })
        task_id = create_response.json()["id"]

        # Update only priority
        response = client.put(f"/api/tasks/{task_id}", json={
            "priority": "high"
        })

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Original"  # unchanged
        assert data["priority"] == "high"  # updated

    def test_update_task_not_found(self, client):
        """Test updating non-existent task returns 404"""
        response = client.put("/api/tasks/999", json={
            "title": "Updated"
        })

        assert response.status_code == 404


class TestDeleteTask:
    """Test task deletion endpoint"""

    def test_delete_task_success(self, client):
        """Test deleting an existing task"""
        # Create task
        create_response = client.post("/api/tasks", json={"title": "Delete Me"})
        task_id = create_response.json()["id"]

        # Delete task
        response = client.delete(f"/api/tasks/{task_id}")

        assert response.status_code == 204

        # Verify deletion
        get_response = client.get(f"/api/tasks/{task_id}")
        assert get_response.status_code == 404

    def test_delete_task_not_found(self, client):
        """Test deleting non-existent task returns 404"""
        response = client.delete("/api/tasks/999")

        assert response.status_code == 404


class TestCompleteTask:
    """Test task completion endpoint"""

    def test_complete_task_success(self, client):
        """Test marking task as complete"""
        # Create task
        create_response = client.post("/api/tasks", json={"title": "Complete Me"})
        task_id = create_response.json()["id"]

        # Complete task
        response = client.patch(f"/api/tasks/{task_id}/complete")

        assert response.status_code == 200
        data = response.json()
        assert data["completed"] is True

        # Verify via get
        get_response = client.get(f"/api/tasks/{task_id}")
        assert get_response.json()["completed"] is True

    def test_complete_task_not_found(self, client):
        """Test completing non-existent task returns 404"""
        response = client.patch("/api/tasks/999/complete")

        assert response.status_code == 404


class TestCompleteWorkflow:
    """Test complete workflows combining multiple operations"""

    def test_create_update_complete_delete_workflow(self, client):
        """Test full lifecycle of a task"""
        # 1. Create
        create_response = client.post("/api/tasks", json={
            "title": "Workflow Task",
            "priority": "low"
        })
        assert create_response.status_code == 201
        task_id = create_response.json()["id"]

        # 2. Update
        update_response = client.put(f"/api/tasks/{task_id}", json={
            "priority": "high"
        })
        assert update_response.status_code == 200
        assert update_response.json()["priority"] == "high"

        # 3. Complete
        complete_response = client.patch(f"/api/tasks/{task_id}/complete")
        assert complete_response.status_code == 200
        assert complete_response.json()["completed"] is True

        # 4. Delete
        delete_response = client.delete(f"/api/tasks/{task_id}")
        assert delete_response.status_code == 204

        # 5. Verify deletion
        get_response = client.get(f"/api/tasks/{task_id}")
        assert get_response.status_code == 404
