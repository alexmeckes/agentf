# Task Management Toolkit Plugin

A complete Claude Code plugin demonstrating best practices for building task management APIs.

## What's Included

### Slash Commands
- `/api-spec` - Generate OpenAPI specification
- `/task-flow` - Common task management workflows

### Subagents
- `api-specialist` - Expert in REST API design
- `db-optimizer` - Database query optimization

### Skills
- `crud-operations` - CRUD endpoint patterns
- `api-versioning` - API versioning strategies

## Installation

### From Local Directory

```bash
/plugin add /path/to/sample-plugin
```

### From Marketplace (if published)

```bash
/plugin marketplace add anthropics/skills
/plugin install task-management-toolkit
```

## Usage

Once installed, the plugin's features are automatically available:

### Slash Commands

```bash
# Generate OpenAPI spec for your API
/api-spec

# Get task management workflow suggestions
/task-flow create-update-delete
```

### Skills (Auto-Trigger)

Just ask Claude naturally:
- "Create CRUD endpoints for tasks" → `crud-operations` skill triggers
- "How should I version this API?" → `api-versioning` skill triggers

### Subagents

Invoke explicitly when needed:
- "Use api-specialist subagent to review my endpoints"
- "Have db-optimizer subagent check my queries"

## Features

### 1. API Specification Command (`/api-spec`)

Generates OpenAPI 3.0 specification for your API endpoints.

**Usage:**
```
/api-spec
```

Analyzes your code and creates comprehensive API documentation.

### 2. Task Flow Command (`/task-flow`)

Provides implementation patterns for common task management workflows.

**Usage:**
```
/task-flow [workflow-name]
```

**Available workflows:**
- `create-update-delete` - Basic CRUD operations
- `status-transitions` - Task status workflow
- `assignment` - Task assignment patterns
- `priorities` - Priority management
- `due-dates` - Due date handling

### 3. CRUD Operations Skill

Automatically triggers when creating CRUD endpoints.

**Provides:**
- Consistent endpoint structure
- Proper HTTP methods and status codes
- Validation patterns
- Error handling
- Test generation

### 4. API Versioning Skill

Helps implement API versioning strategies.

**Covers:**
- URL versioning (`/v1/tasks`)
- Header versioning
- Content negotiation
- Deprecation strategies
- Migration guides

### 5. API Specialist Subagent

Expert in REST API design with focus on:
- RESTful principles
- HTTP semantics
- Resource modeling
- Hypermedia (HATEOAS)
- API security

### 6. DB Optimizer Subagent

Specialized in database performance:
- Query optimization
- Index recommendations
- N+1 query detection
- Connection pooling
- Caching strategies

## Configuration

### Plugin Settings

The plugin works out-of-the-box but can be configured:

```json
{
  "plugins": {
    "task-management-toolkit": {
      "enabled": true,
      "api_style": "REST",
      "default_version": "v1",
      "enable_hateoas": false
    }
  }
}
```

## Examples

### Example 1: Create Complete CRUD API

```
User: "Create a complete CRUD API for tasks"

→ crud-operations skill triggers
→ Creates all CRUD endpoints
→ Adds validation
→ Generates tests
→ Creates OpenAPI spec
```

### Example 2: Optimize Existing API

```
User: "Use db-optimizer to improve my task queries"

→ db-optimizer subagent analyzes code
→ Identifies N+1 queries
→ Recommends indexes
→ Shows optimized queries
```

### Example 3: Version API

```
User: "How should I add v2 of my API?"

→ api-versioning skill triggers
→ Explains versioning strategies
→ Shows implementation patterns
→ Provides migration guide
```

## Best Practices

This plugin follows these principles:

1. **Consistent API Design** - RESTful conventions
2. **Comprehensive Testing** - >80% coverage target
3. **Clear Documentation** - OpenAPI specs generated
4. **Performance First** - Optimized queries by default
5. **Security Mindful** - Input validation, auth patterns

## Compatibility

- **Claude Code:** 0.1.0+
- **Languages:** Python, JavaScript/TypeScript, Go
- **Frameworks:** FastAPI, Express, Gin
- **Databases:** PostgreSQL, MySQL, SQLite

## Troubleshooting

### Plugin Not Loading

1. Check plugin path is correct
2. Verify `plugin.json` is valid
3. Restart Claude Code
4. Run `/plugin list` to see installed plugins

### Skills Not Triggering

- Ensure descriptions in SKILL.md are clear
- Try explicitly mentioning the skill name
- Check Claude Code version (0.1.0+ required)

### Commands Not Found

- Run `/help` to see available commands
- Plugin commands show "(plugin)" suffix
- Verify plugin is enabled: `/plugin list`

## Development

Want to modify this plugin?

1. Clone the repository
2. Edit files in `sample-plugin/`
3. Test locally: `/plugin add /path/to/sample-plugin`
4. Share with team or publish to marketplace

## Contributing

Found a bug or want to add a feature?

1. Open an issue
2. Submit a pull request
3. Follow the contribution guidelines

## License

MIT License - Free to use and modify

## Support

- Issues: https://github.com/yourusername/advanced-claude-code/issues
- Docs: See main README.md
- Examples: Check `.claude/` directory

## Changelog

### v1.0.0 (2024-01-15)
- Initial release
- CRUD operations skill
- API versioning skill
- API specialist subagent
- DB optimizer subagent
- /api-spec command
- /task-flow command

## Credits

Created as part of the Advanced Claude Code presentation.

**Author:** Alex Meckes
**Role:** TPM → GenAI, Learning & Community
