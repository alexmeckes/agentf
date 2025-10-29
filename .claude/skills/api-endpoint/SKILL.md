---
name: api-endpoint
description: Create REST API endpoints with proper structure, validation, error handling, and comprehensive tests
version: 1.0.0
---

# API Endpoint Creation Skill

## Overview

This skill provides a structured approach to creating REST API endpoints following best practices for validation, error handling, testing, and documentation.

## When to Use

This skill automatically triggers when you:
- Ask to create a new API endpoint
- Request to add a REST route
- Mention building an API feature
- Need to implement CRUD operations

## Endpoint Creation Workflow

### 1. Define Data Models

**Request Model:**
```python
from pydantic import BaseModel, Field

class CreateTaskRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
```

**Response Model:**
```python
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    priority: str
    created_at: datetime
    updated_at: datetime
```

### 2. Create the Endpoint

**File Structure:**
```
api/
├── routes/
│   └── tasks.py          # Endpoint implementation
├── models/
│   └── task.py           # Data models
├── services/
│   └── task_service.py   # Business logic
└── tests/
    └── test_tasks.py     # Tests
```

**Basic Endpoint Pattern:**
```python
from fastapi import APIRouter, HTTPException, status
from typing import List

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: CreateTaskRequest) -> TaskResponse:
    """
    Create a new task.

    Args:
        task: Task creation data

    Returns:
        Created task with ID and timestamps

    Raises:
        HTTPException: If validation fails or database error
    """
    try:
        # Business logic
        result = await task_service.create(task)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
```

### 3. Implement Validation

**Input Validation:**
- Use Pydantic models for automatic validation
- Add custom validators for complex rules
- Validate business logic constraints

**Example Custom Validator:**
```python
from pydantic import validator

class CreateTaskRequest(BaseModel):
    title: str
    due_date: datetime | None = None

    @validator('due_date')
    def due_date_must_be_future(cls, v):
        if v and v < datetime.now():
            raise ValueError('due_date must be in the future')
        return v
```

### 4. Add Error Handling

**Standard Error Responses:**
```python
# 400 Bad Request - Validation errors
raise HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail={"message": "Invalid input", "errors": errors}
)

# 404 Not Found - Resource not found
raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Task with id {task_id} not found"
)

# 409 Conflict - Business logic conflict
raise HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail="Task with this title already exists"
)

# 500 Internal Server Error - Unexpected errors
raise HTTPException(
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    detail="An unexpected error occurred"
)
```

### 5. Write Comprehensive Tests

**Test Structure:**
```python
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_task_success(client: AsyncClient):
    """Test successful task creation"""
    response = await client.post("/tasks/", json={
        "title": "Test Task",
        "priority": "high"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["priority"] == "high"
    assert "id" in data

@pytest.mark.asyncio
async def test_create_task_invalid_priority(client: AsyncClient):
    """Test task creation with invalid priority"""
    response = await client.post("/tasks/", json={
        "title": "Test Task",
        "priority": "invalid"
    })
    assert response.status_code == 422  # Validation error

@pytest.mark.asyncio
async def test_create_task_empty_title(client: AsyncClient):
    """Test task creation with empty title"""
    response = await client.post("/tasks/", json={
        "title": "",
        "priority": "medium"
    })
    assert response.status_code == 422
```

### 6. Update Router Configuration

Register the new routes in your main application:

```python
from fastapi import FastAPI
from api.routes import tasks

app = FastAPI()
app.include_router(tasks.router)
```

### 7. Document the Endpoint

**OpenAPI Documentation:**
FastAPI auto-generates docs, but enhance with:

```python
@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Creates a new task with the provided details",
    responses={
        201: {"description": "Task created successfully"},
        400: {"description": "Invalid input data"},
        500: {"description": "Internal server error"}
    }
)
```

## Best Practices

### Do's ✅

- Use proper HTTP status codes (200, 201, 400, 404, 500)
- Validate all inputs with Pydantic models
- Write tests for success and error cases
- Use async/await for I/O operations
- Document endpoints with docstrings
- Separate concerns (routes, services, models)
- Handle exceptions gracefully
- Return consistent error format

### Don'ts ❌

- Don't put business logic in route handlers
- Don't return different response structures
- Don't forget to test error cases
- Don't expose internal error details to clients
- Don't skip input validation
- Don't use generic exception handling without logging

## Additional Resources

For detailed examples and patterns, see:
- `resources/examples.md` - Complete endpoint implementations
- `resources/authentication.md` - Adding auth to endpoints
- `resources/pagination.md` - Implementing pagination
- `resources/caching.md` - Response caching strategies

## Quick Checklist

When creating a new endpoint, ensure:

- [ ] Request/response models defined with Pydantic
- [ ] Input validation implemented
- [ ] Error handling for all failure cases
- [ ] At least 3 test cases (success, validation error, not found)
- [ ] Proper HTTP status codes used
- [ ] Endpoint documented with docstring
- [ ] Router registered in main app
- [ ] Business logic separated into service layer

## Common HTTP Methods

### POST - Create Resource
```python
@router.post("/", status_code=201)
async def create_resource(data: CreateModel) -> ResourceModel:
    ...
```

### GET - Retrieve Resource(s)
```python
@router.get("/{id}")
async def get_resource(id: int) -> ResourceModel:
    ...

@router.get("/")
async def list_resources(skip: int = 0, limit: int = 100) -> List[ResourceModel]:
    ...
```

### PUT - Full Update
```python
@router.put("/{id}")
async def update_resource(id: int, data: UpdateModel) -> ResourceModel:
    ...
```

### PATCH - Partial Update
```python
@router.patch("/{id}")
async def partial_update(id: int, data: PartialUpdateModel) -> ResourceModel:
    ...
```

### DELETE - Remove Resource
```python
@router.delete("/{id}", status_code=204)
async def delete_resource(id: int) -> None:
    ...
```

## Integration with Other Skills

This skill works automatically with:
- **error-handling** skill - For consistent error responses
- **testing** skill - For test generation patterns
- **database** skill - For persistence layer

Claude will automatically compose these skills when appropriate.
