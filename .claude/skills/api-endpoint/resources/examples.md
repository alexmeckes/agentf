# API Endpoint Complete Examples

This file contains complete, working examples of API endpoints following best practices.

## Example 1: Task Management CRUD

### Complete Implementation

**models/task.py:**
```python
from datetime import datetime
from pydantic import BaseModel, Field, validator
from typing import Optional

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, max_length=2000, description="Task description")
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
    due_date: Optional[datetime] = None

    @validator('due_date')
    def due_date_must_be_future(cls, v):
        if v and v < datetime.now():
            raise ValueError('Due date must be in the future')
        return v

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    priority: Optional[str] = Field(None, pattern="^(low|medium|high)$")

class TaskResponse(TaskBase):
    id: int
    created_at: datetime
    updated_at: datetime
    completed: bool = False

    class Config:
        from_attributes = True
```

**routes/tasks.py:**
```python
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from sqlalchemy.orm import Session

from models.task import TaskCreate, TaskUpdate, TaskResponse
from services.task_service import TaskService
from database import get_db

router = APIRouter(prefix="/api/tasks", tags=["tasks"])

@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task"
)
async def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Create a new task with the provided information.

    - **title**: Required, 1-200 characters
    - **description**: Optional, up to 2000 characters
    - **priority**: One of: low, medium, high (default: medium)
    - **due_date**: Optional, must be in the future
    """
    try:
        service = TaskService(db)
        result = await service.create_task(task)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        # Log the error here
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )

@router.get(
    "/",
    response_model=List[TaskResponse],
    summary="List all tasks"
)
async def list_tasks(
    skip: int = 0,
    limit: int = 100,
    priority: Optional[str] = None,
    completed: Optional[bool] = None,
    db: Session = Depends(get_db)
) -> List[TaskResponse]:
    """
    Retrieve a list of tasks with optional filtering.

    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return (max 100)
    - **priority**: Filter by priority (low, medium, high)
    - **completed**: Filter by completion status
    """
    service = TaskService(db)
    tasks = await service.list_tasks(
        skip=skip,
        limit=min(limit, 100),
        priority=priority,
        completed=completed
    )
    return tasks

@router.get(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Get a specific task"
)
async def get_task(
    task_id: int,
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Retrieve a specific task by ID.
    """
    service = TaskService(db)
    task = await service.get_task(task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )

    return task

@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Update a task"
)
async def update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Update an existing task with new information.
    """
    service = TaskService(db)

    try:
        task = await service.update_task(task_id, task_update)

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with id {task_id} not found"
            )

        return task
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task"
)
async def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a specific task by ID.
    """
    service = TaskService(db)
    deleted = await service.delete_task(task_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )

@router.patch(
    "/{task_id}/complete",
    response_model=TaskResponse,
    summary="Mark task as complete"
)
async def complete_task(
    task_id: int,
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Mark a task as completed.
    """
    service = TaskService(db)
    task = await service.complete_task(task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )

    return task
```

**services/task_service.py:**
```python
from typing import List, Optional
from sqlalchemy.orm import Session
from datetime import datetime

from models.task import TaskCreate, TaskUpdate
from database.models import Task

class TaskService:
    def __init__(self, db: Session):
        self.db = db

    async def create_task(self, task_data: TaskCreate) -> Task:
        """Create a new task"""
        db_task = Task(**task_data.dict())
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    async def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID"""
        return self.db.query(Task).filter(Task.id == task_id).first()

    async def list_tasks(
        self,
        skip: int = 0,
        limit: int = 100,
        priority: Optional[str] = None,
        completed: Optional[bool] = None
    ) -> List[Task]:
        """List tasks with optional filtering"""
        query = self.db.query(Task)

        if priority:
            query = query.filter(Task.priority == priority)

        if completed is not None:
            query = query.filter(Task.completed == completed)

        return query.offset(skip).limit(limit).all()

    async def update_task(self, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
        """Update a task"""
        db_task = await self.get_task(task_id)

        if not db_task:
            return None

        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)

        db_task.updated_at = datetime.now()
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    async def delete_task(self, task_id: int) -> bool:
        """Delete a task"""
        db_task = await self.get_task(task_id)

        if not db_task:
            return False

        self.db.delete(db_task)
        self.db.commit()
        return True

    async def complete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as complete"""
        db_task = await self.get_task(task_id)

        if not db_task:
            return None

        db_task.completed = True
        db_task.updated_at = datetime.now()
        self.db.commit()
        self.db.refresh(db_task)
        return db_task
```

**tests/test_tasks.py:**
```python
import pytest
from httpx import AsyncClient
from datetime import datetime, timedelta

@pytest.mark.asyncio
class TestTaskEndpoints:

    async def test_create_task_success(self, client: AsyncClient):
        """Test successful task creation"""
        response = await client.post("/api/tasks/", json={
            "title": "Test Task",
            "description": "Test description",
            "priority": "high"
        })

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Task"
        assert data["priority"] == "high"
        assert "id" in data
        assert "created_at" in data

    async def test_create_task_minimal(self, client: AsyncClient):
        """Test task creation with minimal data"""
        response = await client.post("/api/tasks/", json={
            "title": "Minimal Task"
        })

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Minimal Task"
        assert data["priority"] == "medium"  # default

    async def test_create_task_invalid_priority(self, client: AsyncClient):
        """Test task creation with invalid priority"""
        response = await client.post("/api/tasks/", json={
            "title": "Test Task",
            "priority": "urgent"  # invalid
        })

        assert response.status_code == 422

    async def test_create_task_empty_title(self, client: AsyncClient):
        """Test task creation with empty title"""
        response = await client.post("/api/tasks/", json={
            "title": ""
        })

        assert response.status_code == 422

    async def test_create_task_future_due_date(self, client: AsyncClient):
        """Test task creation with future due date"""
        future_date = (datetime.now() + timedelta(days=7)).isoformat()

        response = await client.post("/api/tasks/", json={
            "title": "Future Task",
            "due_date": future_date
        })

        assert response.status_code == 201

    async def test_create_task_past_due_date(self, client: AsyncClient):
        """Test task creation with past due date (should fail)"""
        past_date = (datetime.now() - timedelta(days=1)).isoformat()

        response = await client.post("/api/tasks/", json={
            "title": "Past Task",
            "due_date": past_date
        })

        assert response.status_code == 422

    async def test_list_tasks(self, client: AsyncClient):
        """Test listing tasks"""
        # Create some tasks first
        await client.post("/api/tasks/", json={"title": "Task 1"})
        await client.post("/api/tasks/", json={"title": "Task 2"})

        response = await client.get("/api/tasks/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 2

    async def test_list_tasks_with_filter(self, client: AsyncClient):
        """Test listing tasks with priority filter"""
        await client.post("/api/tasks/", json={"title": "High Priority", "priority": "high"})

        response = await client.get("/api/tasks/?priority=high")

        assert response.status_code == 200
        data = response.json()
        for task in data:
            assert task["priority"] == "high"

    async def test_get_task(self, client: AsyncClient):
        """Test getting a specific task"""
        # Create task
        create_response = await client.post("/api/tasks/", json={"title": "Get Me"})
        task_id = create_response.json()["id"]

        # Get task
        response = await client.get(f"/api/tasks/{task_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == "Get Me"

    async def test_get_task_not_found(self, client: AsyncClient):
        """Test getting non-existent task"""
        response = await client.get("/api/tasks/999999")
        assert response.status_code == 404

    async def test_update_task(self, client: AsyncClient):
        """Test updating a task"""
        # Create task
        create_response = await client.post("/api/tasks/", json={"title": "Original"})
        task_id = create_response.json()["id"]

        # Update task
        response = await client.put(f"/api/tasks/{task_id}", json={
            "title": "Updated",
            "priority": "high"
        })

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated"
        assert data["priority"] == "high"

    async def test_delete_task(self, client: AsyncClient):
        """Test deleting a task"""
        # Create task
        create_response = await client.post("/api/tasks/", json={"title": "Delete Me"})
        task_id = create_response.json()["id"]

        # Delete task
        response = await client.delete(f"/api/tasks/{task_id}")
        assert response.status_code == 204

        # Verify deletion
        get_response = await client.get(f"/api/tasks/{task_id}")
        assert get_response.status_code == 404

    async def test_complete_task(self, client: AsyncClient):
        """Test marking task as complete"""
        # Create task
        create_response = await client.post("/api/tasks/", json={"title": "Complete Me"})
        task_id = create_response.json()["id"]

        # Complete task
        response = await client.patch(f"/api/tasks/{task_id}/complete")

        assert response.status_code == 200
        data = response.json()
        assert data["completed"] is True
```

## Example 2: User Authentication Endpoint

**routes/auth.py:**
```python
from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta

from models.user import UserCreate, UserResponse, Token
from services.auth_service import AuthService
from core.security import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter(prefix="/api/auth", tags=["authentication"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate) -> UserResponse:
    """
    Register a new user account.
    """
    service = AuthService()

    try:
        new_user = await service.create_user(user)
        return new_user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Login with username and password to receive an access token.
    """
    service = AuthService()

    user = await service.authenticate_user(form_data.username, form_data.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}
```

This demonstrates a complete, production-ready API implementation with proper structure, validation, error handling, and comprehensive tests.
