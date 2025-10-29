---
description: Generate OpenAPI 3.0 specification for your API endpoints
---

# Generate API Specification

Generate a comprehensive OpenAPI 3.0 specification document for your API.

## What This Does

1. **Scans your codebase** for API endpoints
2. **Extracts route information** (methods, paths, parameters)
3. **Documents request/response models** from code
4. **Generates OpenAPI 3.0 spec** in YAML or JSON format
5. **Adds examples** from test files or docstrings

## Process

### Step 1: Discover Endpoints

Scanning for API routes in:
- FastAPI: `@router.get`, `@router.post`, etc.
- Express: `app.get`, `router.post`, etc.
- Gin (Go): `router.GET`, `router.POST`, etc.

### Step 2: Extract Metadata

From each endpoint, extract:
- HTTP method
- Path and path parameters
- Query parameters
- Request body schema
- Response schema
- Status codes
- Descriptions from docstrings

### Step 3: Generate Specification

Create OpenAPI 3.0 structure:

```yaml
openapi: 3.0.0
info:
  title: Your API
  version: 1.0.0
  description: API description

servers:
  - url: https://api.example.com/v1
    description: Production server

paths:
  /tasks:
    get:
      summary: List all tasks
      parameters:
        - name: skip
          in: query
          schema:
            type: integer
            default: 0
        - name: limit
          in: query
          schema:
            type: integer
            default: 100
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/Task'

components:
  schemas:
    Task:
      type: object
      required:
        - title
      properties:
        id:
          type: integer
        title:
          type: string
          minLength: 1
          maxLength: 200
        priority:
          type: string
          enum: [low, medium, high]
```

### Step 4: Save & Validate

- Save to `openapi.yaml` (or `openapi.json`)
- Validate against OpenAPI 3.0 schema
- Report any issues found

## Output

You'll receive:
- Complete OpenAPI specification file
- Summary of endpoints documented
- Any warnings or missing information
- Suggestions for improvement

## Next Steps

After generation:

1. **Review the spec** - Verify accuracy
2. **Host the docs** - Use Swagger UI or Redoc
3. **Generate client SDKs** - Use openapi-generator
4. **Keep updated** - Regenerate when API changes

## Interactive Documentation

Host your spec with:

**Swagger UI:**
```bash
npm install -g swagger-ui-watcher
swagger-ui-watcher openapi.yaml
```

**Redoc:**
```bash
npx @redocly/cli preview-docs openapi.yaml
```

Now analyzing your codebase for API endpoints...
