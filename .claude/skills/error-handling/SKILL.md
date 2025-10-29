---
name: error-handling
description: Implement consistent error handling patterns with proper logging, user-friendly messages, and appropriate status codes
version: 1.0.0
---

# Error Handling Skill

## Overview

This skill provides structured approaches to error handling across different types of applications, ensuring consistent, user-friendly error responses with proper logging and debugging support.

## When to Use

Auto-triggers when:
- Implementing exception handling
- Adding try-catch blocks
- Creating error responses
- Handling API errors
- Debugging failures

## Core Principles

### 1. Separate User-Facing from Internal Errors

**User-facing errors:**
- Clear, actionable messages
- No technical jargon
- No sensitive information
- Consistent format

**Internal errors:**
- Detailed stack traces
- Full context
- Logged for debugging
- Never exposed to users

### 2. Use Appropriate Status Codes

**HTTP Status Codes:**
- `200 OK` - Success
- `201 Created` - Resource created
- `204 No Content` - Success with no response body
- `400 Bad Request` - Client validation error
- `401 Unauthorized` - Authentication required
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource doesn't exist
- `409 Conflict` - Business logic conflict
- `422 Unprocessable Entity` - Semantic validation error
- `500 Internal Server Error` - Unexpected server error
- `503 Service Unavailable` - Temporary outage

### 3. Consistent Error Format

**Standard Error Response:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input provided",
    "details": [
      {
        "field": "email",
        "issue": "must be a valid email address"
      }
    ],
    "timestamp": "2024-01-15T10:30:00Z",
    "request_id": "req_abc123"
  }
}
```

## Implementation Patterns

### Python/FastAPI

**Base Exception Classes:**
```python
class AppException(Exception):
    """Base exception for application errors"""
    def __init__(self, message: str, code: str = "INTERNAL_ERROR", details: dict = None):
        self.message = message
        self.code = code
        self.details = details or {}
        super().__init__(self.message)

class ValidationError(AppException):
    """Raised when input validation fails"""
    def __init__(self, message: str, details: dict = None):
        super().__init__(message, code="VALIDATION_ERROR", details=details)

class NotFoundError(AppException):
    """Raised when a resource is not found"""
    def __init__(self, resource: str, identifier: str):
        message = f"{resource} with id '{identifier}' not found"
        super().__init__(message, code="NOT_FOUND")

class ConflictError(AppException):
    """Raised when there's a business logic conflict"""
    def __init__(self, message: str, details: dict = None):
        super().__init__(message, code="CONFLICT", details=details)
```

**Global Exception Handler:**
```python
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
import logging

logger = logging.getLogger(__name__)

app = FastAPI()

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    """Handle application-specific exceptions"""
    logger.warning(f"{exc.code}: {exc.message}", extra={"details": exc.details})

    status_map = {
        "VALIDATION_ERROR": status.HTTP_400_BAD_REQUEST,
        "NOT_FOUND": status.HTTP_404_NOT_FOUND,
        "CONFLICT": status.HTTP_409_CONFLICT,
    }

    return JSONResponse(
        status_code=status_map.get(exc.code, status.HTTP_500_INTERNAL_SERVER_ERROR),
        content={
            "error": {
                "code": exc.code,
                "message": exc.message,
                "details": exc.details
            }
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle Pydantic validation errors"""
    errors = []
    for error in exc.errors():
        errors.append({
            "field": ".".join(str(x) for x in error["loc"][1:]),
            "issue": error["msg"]
        })

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Invalid input provided",
                "details": errors
            }
        }
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handle unexpected exceptions"""
    logger.error(f"Unexpected error: {str(exc)}", exc_info=True)

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "An unexpected error occurred. Please try again later."
            }
        }
    )
```

**Using in Endpoints:**
```python
@router.get("/tasks/{task_id}")
async def get_task(task_id: int):
    """Get task with proper error handling"""
    task = await task_service.get_task(task_id)

    if not task:
        raise NotFoundError(resource="Task", identifier=str(task_id))

    return task

@router.post("/tasks")
async def create_task(task: TaskCreate):
    """Create task with validation"""
    # Check for duplicates
    existing = await task_service.find_by_title(task.title)
    if existing:
        raise ConflictError(
            message="Task with this title already exists",
            details={"existing_id": existing.id}
        )

    try:
        return await task_service.create(task)
    except DatabaseError as e:
        logger.error(f"Database error creating task: {e}", exc_info=True)
        raise AppException(
            message="Unable to create task. Please try again.",
            code="DATABASE_ERROR"
        )
```

### JavaScript/Node.js

**Error Classes:**
```javascript
class AppError extends Error {
  constructor(message, code = 'INTERNAL_ERROR', statusCode = 500, details = {}) {
    super(message);
    this.code = code;
    this.statusCode = statusCode;
    this.details = details;
    this.name = this.constructor.name;
    Error.captureStackTrace(this, this.constructor);
  }
}

class ValidationError extends AppError {
  constructor(message, details = {}) {
    super(message, 'VALIDATION_ERROR', 400, details);
  }
}

class NotFoundError extends AppError {
  constructor(resource, identifier) {
    super(
      `${resource} with id '${identifier}' not found`,
      'NOT_FOUND',
      404
    );
  }
}

class ConflictError extends AppError {
  constructor(message, details = {}) {
    super(message, 'CONFLICT', 409, details);
  }
}
```

**Express Middleware:**
```javascript
// Error handler middleware (must be last)
app.use((err, req, res, next) => {
  // Log error
  if (err.statusCode >= 500) {
    logger.error('Server error:', {
      error: err.message,
      stack: err.stack,
      code: err.code
    });
  } else {
    logger.warn('Client error:', {
      error: err.message,
      code: err.code
    });
  }

  // Handle different error types
  if (err instanceof AppError) {
    return res.status(err.statusCode).json({
      error: {
        code: err.code,
        message: err.message,
        details: err.details
      }
    });
  }

  // Handle validation errors (from express-validator)
  if (err.name === 'ValidationError') {
    return res.status(400).json({
      error: {
        code: 'VALIDATION_ERROR',
        message: 'Invalid input provided',
        details: err.errors
      }
    });
  }

  // Unknown errors
  res.status(500).json({
    error: {
      code: 'INTERNAL_ERROR',
      message: 'An unexpected error occurred'
    }
  });
});
```

**Async Error Wrapper:**
```javascript
// Wrapper to catch async errors
const asyncHandler = (fn) => (req, res, next) => {
  Promise.resolve(fn(req, res, next)).catch(next);
};

// Usage
app.get('/tasks/:id', asyncHandler(async (req, res) => {
  const task = await taskService.getTask(req.params.id);

  if (!task) {
    throw new NotFoundError('Task', req.params.id);
  }

  res.json(task);
}));
```

## Logging Best Practices

### Structured Logging

**Python:**
```python
import logging
import json

class StructuredFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
        }

        if hasattr(record, "extra"):
            log_data.update(record.extra)

        return json.dumps(log_data)

# Configure logger
logger = logging.getLogger(__name__)
handler = logging.StreamHandler()
handler.setFormatter(StructuredFormatter())
logger.addHandler(handler)

# Usage
logger.error(
    "Failed to process request",
    extra={
        "user_id": user_id,
        "request_id": request_id,
        "error_type": type(e).__name__
    }
)
```

### What to Log

**DO Log:**
- Error messages and codes
- Request IDs for tracing
- User IDs (hashed if sensitive)
- Timestamps
- Stack traces for 500 errors
- Business-critical operations

**DON'T Log:**
- Passwords or secrets
- Full credit card numbers
- Personal identifiable information (PII)
- Session tokens
- Full request bodies with sensitive data

## Testing Error Handling

```python
@pytest.mark.asyncio
async def test_get_task_not_found(client: AsyncClient):
    """Test 404 error response"""
    response = await client.get("/api/tasks/999999")

    assert response.status_code == 404
    data = response.json()
    assert data["error"]["code"] == "NOT_FOUND"
    assert "not found" in data["error"]["message"].lower()

@pytest.mark.asyncio
async def test_create_task_validation_error(client: AsyncClient):
    """Test validation error response"""
    response = await client.post("/api/tasks/", json={
        "title": "",  # Invalid: empty
        "priority": "invalid"  # Invalid: not in enum
    })

    assert response.status_code == 422
    data = response.json()
    assert data["error"]["code"] == "VALIDATION_ERROR"
    assert "details" in data["error"]

@pytest.mark.asyncio
async def test_create_duplicate_task_conflict(client: AsyncClient):
    """Test conflict error response"""
    # Create first task
    await client.post("/api/tasks/", json={"title": "Unique Task"})

    # Try to create duplicate
    response = await client.post("/api/tasks/", json={"title": "Unique Task"})

    assert response.status_code == 409
    data = response.json()
    assert data["error"]["code"] == "CONFLICT"
```

## Best Practices Checklist

- [ ] Custom exception classes for different error types
- [ ] Global exception handler configured
- [ ] Consistent error response format
- [ ] Appropriate HTTP status codes
- [ ] User-friendly error messages
- [ ] Detailed internal logging (no PII)
- [ ] Stack traces for 500 errors
- [ ] Request IDs for tracing
- [ ] Tests for error cases
- [ ] Documentation of error codes

## Common Pitfalls to Avoid

1. **Exposing internal details** - Never show stack traces or DB errors to users
2. **Generic error messages** - Be specific about what went wrong
3. **Inconsistent format** - Use the same structure for all errors
4. **Missing logging** - Always log errors with context
5. **Wrong status codes** - Use semantically correct HTTP codes
6. **Swallowing errors** - Don't catch and ignore without logging
7. **Logging sensitive data** - Filter PII and secrets

## Integration

This skill automatically works with:
- **api-endpoint** skill - Error handling for API routes
- **logging** skill - Structured logging patterns
- **testing** skill - Error case test generation
