"""
Task Management API

A simple FastAPI application demonstrating best practices for API development.
This example showcases patterns that trigger Claude Code skills and subagents.
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


# ============================================================================
# Data Models
# ============================================================================

class Priority(str, Enum):
    """Task priority levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskBase(BaseModel):
    """Base task model with common fields"""
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, max_length=2000, description="Task description")
    priority: Priority = Field(default=Priority.MEDIUM, description="Task priority")
    due_date: Optional[datetime] = Field(None, description="Task due date")

    @validator('due_date')
    def due_date_must_be_future(cls, v):
        """Validate that due date is in the future"""
        if v and v < datetime.now():
            raise ValueError('Due date must be in the future')
        return v


class TaskCreate(TaskBase):
    """Model for creating a new task"""
    pass


class TaskUpdate(BaseModel):
    """Model for updating an existing task (all fields optional)"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    priority: Optional[Priority] = None
    due_date: Optional[datetime] = None

    @validator('due_date')
    def due_date_must_be_future(cls, v):
        """Validate that due date is in the future"""
        if v and v < datetime.now():
            raise ValueError('Due date must be in the future')
        return v


class TaskResponse(TaskBase):
    """Model for task responses (includes generated fields)"""
    id: int
    completed: bool = False
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    """Standard error response format"""
    code: str
    message: str
    details: dict = {}


# ============================================================================
# In-Memory Data Store (for demo purposes)
# ============================================================================

class TaskStore:
    """Simple in-memory storage for tasks"""

    def __init__(self):
        self.tasks: dict[int, dict] = {}
        self.next_id = 1

    def create(self, task_data: TaskCreate) -> dict:
        """Create a new task"""
        task = {
            "id": self.next_id,
            **task_data.dict(),
            "completed": False,
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get(self, task_id: int) -> Optional[dict]:
        """Get a task by ID"""
        return self.tasks.get(task_id)

    def list(
        self,
        skip: int = 0,
        limit: int = 100,
        priority: Optional[str] = None,
        completed: Optional[bool] = None
    ) -> List[dict]:
        """List tasks with optional filtering"""
        tasks = list(self.tasks.values())

        # Apply filters
        if priority:
            tasks = [t for t in tasks if t["priority"] == priority]
        if completed is not None:
            tasks = [t for t in tasks if t["completed"] == completed]

        # Apply pagination
        return tasks[skip:skip + limit]

    def update(self, task_id: int, task_data: TaskUpdate) -> Optional[dict]:
        """Update an existing task"""
        task = self.tasks.get(task_id)
        if not task:
            return None

        # Update only provided fields
        update_data = task_data.dict(exclude_unset=True)
        task.update(update_data)
        task["updated_at"] = datetime.now()

        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task"""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def complete(self, task_id: int) -> Optional[dict]:
        """Mark a task as completed"""
        task = self.tasks.get(task_id)
        if not task:
            return None

        task["completed"] = True
        task["updated_at"] = datetime.now()
        return task


# ============================================================================
# FastAPI Application
# ============================================================================

app = FastAPI(
    title="Task Management API",
    description="A simple task management API demonstrating best practices",
    version="1.0.0"
)

# Initialize task store
task_store = TaskStore()


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/", tags=["health"])
async def root():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": "Task Management API",
        "version": "1.0.0"
    }


@app.post(
    "/api/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["tasks"],
    summary="Create a new task"
)
async def create_task(task: TaskCreate) -> TaskResponse:
    """
    Create a new task with the provided information.

    - **title**: Required, 1-200 characters
    - **description**: Optional, up to 2000 characters
    - **priority**: One of: low, medium, high (default: medium)
    - **due_date**: Optional, must be in the future
    """
    try:
        result = task_store.create(task)
        return TaskResponse(**result)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"code": "VALIDATION_ERROR", "message": str(e)}
        )


@app.get(
    "/api/tasks",
    response_model=List[TaskResponse],
    tags=["tasks"],
    summary="List all tasks"
)
async def list_tasks(
    skip: int = 0,
    limit: int = 100,
    priority: Optional[str] = None,
    completed: Optional[bool] = None
) -> List[TaskResponse]:
    """
    Retrieve a list of tasks with optional filtering.

    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return (max 100)
    - **priority**: Filter by priority (low, medium, high)
    - **completed**: Filter by completion status
    """
    tasks = task_store.list(
        skip=skip,
        limit=min(limit, 100),
        priority=priority,
        completed=completed
    )
    return [TaskResponse(**task) for task in tasks]


@app.get(
    "/api/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["tasks"],
    summary="Get a specific task"
)
async def get_task(task_id: int) -> TaskResponse:
    """
    Retrieve a specific task by ID.
    """
    task = task_store.get(task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "NOT_FOUND",
                "message": f"Task with id {task_id} not found"
            }
        )

    return TaskResponse(**task)


@app.put(
    "/api/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["tasks"],
    summary="Update a task"
)
async def update_task(task_id: int, task_update: TaskUpdate) -> TaskResponse:
    """
    Update an existing task with new information.
    """
    try:
        task = task_store.update(task_id, task_update)

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={
                    "code": "NOT_FOUND",
                    "message": f"Task with id {task_id} not found"
                }
            )

        return TaskResponse(**task)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"code": "VALIDATION_ERROR", "message": str(e)}
        )


@app.delete(
    "/api/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["tasks"],
    summary="Delete a task"
)
async def delete_task(task_id: int):
    """
    Delete a specific task by ID.
    """
    deleted = task_store.delete(task_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "NOT_FOUND",
                "message": f"Task with id {task_id} not found"
            }
        )


@app.patch(
    "/api/tasks/{task_id}/complete",
    response_model=TaskResponse,
    tags=["tasks"],
    summary="Mark task as complete"
)
async def complete_task(task_id: int) -> TaskResponse:
    """
    Mark a task as completed.
    """
    task = task_store.complete(task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "NOT_FOUND",
                "message": f"Task with id {task_id} not found"
            }
        )

    return TaskResponse(**task)


# ============================================================================
# Development Server
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    print("🚀 Starting Task Management API...")
    print("📝 API Documentation: http://localhost:8000/docs")
    print("📚 Alternative Docs: http://localhost:8000/redoc")

    uvicorn.run(app, host="0.0.0.0", port=8000)
