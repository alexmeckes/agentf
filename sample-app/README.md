# Sample Task Management API

A working example demonstrating all the advanced Claude Code features in action.

## Overview

This is a simple FastAPI-based task management API that showcases:
- ✅ API endpoints following best practices
- ✅ Proper error handling
- ✅ Input validation with Pydantic
- ✅ Example tests
- ✅ Code structure for skills to reference

## Project Structure

```
sample-app/
├── api/
│   ├── tasks.py          # Task endpoints (CRUD)
│   └── users.py          # User endpoints (example)
├── tests/
│   └── test_tasks.py     # Example tests
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Setup

### Prerequisites

- Python 3.9+
- pip

### Installation

```bash
# Navigate to sample-app directory
cd sample-app

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Running the API

```bash
# Start the development server
python api/tasks.py
```

The API will be available at: `http://localhost:8000`

### API Documentation

Once running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Example Requests

**Create a task:**
```bash
curl -X POST http://localhost:8000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete documentation",
    "priority": "high",
    "description": "Write comprehensive API docs"
  }'
```

**List tasks:**
```bash
curl http://localhost:8000/api/tasks
```

**Get specific task:**
```bash
curl http://localhost:8000/api/tasks/1
```

**Update task:**
```bash
curl -X PUT http://localhost:8000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated title",
    "priority": "medium"
  }'
```

**Delete task:**
```bash
curl -X DELETE http://localhost:8000/api/tasks/1
```

## Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest tests/

# Run with coverage
pytest tests/ --cov=api --cov-report=html
```

## Features Demonstrated

### 1. API Endpoint Skill

Try asking Claude:
```
"Create a new /users endpoint similar to tasks"
```

The `api-endpoint` skill will auto-trigger and create:
- Proper route structure
- Pydantic models
- Validation
- Error handling
- Tests

### 2. Error Handling Skill

The code demonstrates proper error handling:
- Custom exception classes
- Consistent error responses
- Appropriate HTTP status codes
- User-friendly messages

### 3. Hooks Integration

If you have hooks configured, try editing a file:
- `format-on-save.sh` will auto-format
- `run-tests-on-stop.sh` will run tests

### 4. Subagent Workflows

Try these commands:
```
"Use code-reviewer subagent to review api/tasks.py"
"Have test-writer subagent generate more tests"
"Ask doc-writer subagent to document the API"
```

## API Endpoints

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks` | List all tasks (with filters) |
| POST | `/api/tasks` | Create a new task |
| GET | `/api/tasks/{id}` | Get specific task |
| PUT | `/api/tasks/{id}` | Update task |
| DELETE | `/api/tasks/{id}` | Delete task |
| PATCH | `/api/tasks/{id}/complete` | Mark task complete |

### Query Parameters

**GET /api/tasks:**
- `skip` (int) - Pagination offset (default: 0)
- `limit` (int) - Max results (default: 100)
- `priority` (str) - Filter by priority (low, medium, high)
- `completed` (bool) - Filter by completion status

## Data Models

### Task

```python
{
  "id": 1,
  "title": "Task title",
  "description": "Optional description",
  "priority": "high",  # low, medium, or high
  "due_date": "2024-12-31T23:59:59Z",  # Optional
  "completed": false,
  "created_at": "2024-01-15T10:00:00Z",
  "updated_at": "2024-01-15T10:00:00Z"
}
```

## Error Responses

All errors follow this format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable message",
    "details": {}
  }
}
```

**Common error codes:**
- `VALIDATION_ERROR` (400) - Invalid input
- `NOT_FOUND` (404) - Resource not found
- `CONFLICT` (409) - Business logic conflict
- `INTERNAL_ERROR` (500) - Unexpected error

## Extending the Example

### Add a New Endpoint

1. Ask Claude: "Create a /comments endpoint for task comments"
2. The `api-endpoint` skill will trigger automatically
3. Review and adjust as needed

### Add Authentication

1. Ask Claude: "Add JWT authentication to the API"
2. Claude will add auth middleware and protected routes

### Add Database

Currently uses in-memory storage. To add real database:

1. Ask Claude: "Convert to use PostgreSQL with SQLAlchemy"
2. Claude will add models, migrations, and connection handling

## Learning Path

### Beginner

1. Run the API and test endpoints
2. Read the code in `api/tasks.py`
3. Try asking Claude to explain parts of the code
4. Run the tests to see how they work

### Intermediate

1. Ask Claude to add new features (search, sorting, etc.)
2. Use `/review` to get code review feedback
3. Use `/test` to generate more comprehensive tests
4. Try the subagents for specialized tasks

### Advanced

1. Configure hooks for automation
2. Create custom skills for your patterns
3. Build your own subagents
4. Create a plugin bundling your workflow

## Tips for Exploration

**Try asking Claude:**

- "Explain how the validation works in tasks.py"
- "What security improvements could be made?"
- "Add caching to the list endpoint"
- "Create a webhook system for task updates"
- "How would I add rate limiting?"

**Use the commands:**

- `/review api/tasks.py` - Get comprehensive code review
- `/test api/tasks.py` - Generate more tests
- `/deploy staging` - See deployment checklist

**Invoke subagents:**

- "Use code-reviewer to check for security issues"
- "Have test-writer create integration tests"
- "Ask doc-writer to create API documentation"

## Common Issues

### Port Already in Use

If port 8000 is in use:

```python
# Edit tasks.py, change the port
uvicorn.run(app, host="0.0.0.0", port=8001)  # Changed to 8001
```

### Module Not Found

Install dependencies:

```bash
pip install -r requirements.txt
```

### Tests Failing

Ensure you're in the correct directory:

```bash
cd sample-app
pytest tests/
```

## Next Steps

1. **Experiment** - Modify the code and see what happens
2. **Ask Claude** - Use natural language to make changes
3. **Try Skills** - Create new endpoints to trigger skills
4. **Use Subagents** - Get specialized help
5. **Configure Hooks** - Automate your workflow

## Resources

- **Main Presentation:** ../README.md
- **Hooks Examples:** ../.claude/hooks/
- **Skills:** ../.claude/skills/
- **Commands:** ../.claude/commands/
- **Subagents:** ../.claude/agents/

## Feedback

Found an issue or have suggestions? Open an issue in the main repository!

## License

MIT License - Feel free to use as a starting point for your projects
