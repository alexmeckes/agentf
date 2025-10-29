---
description: Initial setup and tour of advanced Claude Code features in this repository
---

# Advanced Claude Code Setup & Tour

Welcome to the Advanced Claude Code demonstration repository!

## What's Included

This repository demonstrates:

✅ **Hooks** - Automated actions (formatting, testing, security checks)
✅ **Skills** - Auto-triggered domain expertise (API patterns, error handling)
✅ **Subagents** - Specialized AI assistants (code review, testing, docs)
✅ **Slash Commands** - Quick workflow templates (this command!)
✅ **Plugins** - Bundled features for distribution

## Quick Tour

### 1. Try the Sample Application

```bash
cd sample-app
python api/tasks.py
```

This is a working task management API that demonstrates all the patterns.

### 2. Test Skills (Auto-Trigger)

Ask me to:
- "Create a new API endpoint for users" → Triggers `api-endpoint` skill
- "Add error handling to tasks.py" → Triggers `error-handling` skill

Skills automatically load when Claude detects relevant tasks!

### 3. Use Slash Commands

Try these commands:
- `/review` - Comprehensive code review
- `/test` - Generate test suite
- `/deploy staging` - Deployment workflow

### 4. Invoke Subagents

Ask me to:
- "Use the code-reviewer subagent to check recent changes"
- "Have the test-writer subagent create tests for tasks.py"
- "Ask the doc-writer subagent to document the API"

Subagents have isolated context windows and specialized expertise.

### 5. See Hooks in Action (Optional Setup)

Hooks require configuration in `~/.claude/settings.json`.

**Example hook setup:**

```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": "/path/to/agentf/.claude/hooks/format-on-save.sh"
      }]
    }]
  }
}
```

See `.claude/hooks/README.md` for complete setup instructions.

## Repository Structure

```
├── .claude/
│   ├── commands/      # Slash commands (like this one!)
│   ├── agents/        # Subagent configurations
│   ├── skills/        # Auto-triggered skills
│   └── hooks/         # Event-driven automation scripts
│
├── sample-app/        # Working example application
│   ├── api/           # API endpoints
│   └── tests/         # Example tests
│
└── sample-plugin/     # Complete plugin example
```

## Next Steps

### Learn More

1. **Read the full presentation:** See README.md for comprehensive explanations
2. **Explore examples:** Each feature has working examples in `.claude/`
3. **Try it yourself:** Ask me to create something and watch features auto-trigger!

### Hands-On Exercise

Try this workflow to see everything in action:

1. **Create new endpoint:** "Create a /users API endpoint"
   - Watch the `api-endpoint` skill auto-trigger
   - See structured endpoint creation

2. **Review the code:** `/review sample-app/api/users.py`
   - Or: "Use code-reviewer subagent to review it"

3. **Generate tests:** `/test sample-app/api/users.py`
   - Or: "Have test-writer subagent create tests"

4. **Document it:** "Use doc-writer subagent to document the users endpoint"

### Install Plugin

To install the sample plugin:

```bash
/plugin add /path/to/agentf/sample-plugin
```

This bundles commands, agents, and skills together!

## Common Questions

**Q: When should I use skills vs slash commands?**
A: Skills auto-trigger (model-invoked), slash commands are manual (user-invoked).

**Q: When should I use subagents?**
A: For complex tasks needing isolated context, parallel work, or specialized expertise.

**Q: What's the difference between hooks and skills?**
A: Hooks are deterministic shell commands at lifecycle events. Skills are AI-powered patterns.

**Q: Can I use these in my own projects?**
A: Yes! Copy the `.claude/` directory or specific features you want to use.

## Resources

- **Full Documentation:** See README.md
- **Hook Examples:** `.claude/hooks/README.md`
- **Setup Guide:** SETUP.md (detailed installation)
- **Claude Code Docs:** https://docs.claude.com/en/docs/claude-code

## Try It Now!

Pick one of these to explore:

1. "Show me how skills work by creating an API endpoint"
2. "Use the code-reviewer subagent to review sample-app/"
3. "Explain the difference between hooks and skills with examples"
4. "Generate tests for the sample application"

Happy exploring! 🚀
