# Setup Guide for Advanced Claude Code Features

This guide walks you through setting up and using all the advanced features demonstrated in this repository.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Feature-by-Feature Setup](#feature-by-feature-setup)
3. [Sample Application](#sample-application)
4. [Verification](#verification)
5. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Prerequisites

- Claude Code CLI installed (version 0.1.0+)
- Git
- Python 3.9+ (for sample app)
- Basic command line knowledge

### 5-Minute Setup

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/advanced-claude-code
cd advanced-claude-code

# 2. Try the sample application
cd sample-app
pip install -r requirements.txt
python api/tasks.py

# 3. In Claude Code, try a slash command
/setup

# 4. Ask Claude to create something
"Create a new API endpoint for comments"
```

That's it! Skills will auto-trigger, commands are ready, and you can start exploring.

---

## Feature-by-Feature Setup

### 1. Skills (No Setup Required!)

**Location:** `.claude/skills/`

Skills work automatically when Claude detects relevant tasks.

**Available Skills:**
- `api-endpoint` - Auto-triggers for API creation
- `error-handling` - Auto-triggers for error handling tasks

**Testing Skills:**

```
# Try these prompts to trigger skills:

"Create a new /users API endpoint"
→ api-endpoint skill auto-triggers

"Add proper error handling to tasks.py"
→ error-handling skill auto-triggers
```

**How it works:**
1. Claude sees your request
2. Checks skill descriptions (30-50 tokens each)
3. Loads full skill content if relevant
4. Applies patterns automatically

**Creating Your Own:**

```bash
mkdir .claude/skills/my-skill

cat > .claude/skills/my-skill/SKILL.md << 'EOF'
---
name: my-skill
description: When to use this skill (be specific!)
---

# My Skill Instructions

[Your instructions here]
EOF
```

### 2. Slash Commands (Ready to Use!)

**Location:** `.claude/commands/`

Commands are immediately available after cloning.

**Available Commands:**
- `/setup` - Repository tour
- `/review [file]` - Code review
- `/test [file]` - Generate tests
- `/deploy [env]` - Deployment workflow

**Using Commands:**

```bash
# List all commands
/help

# Use a command
/review sample-app/api/tasks.py

# Commands with arguments
/deploy staging
```

**Creating Your Own:**

```bash
cat > .claude/commands/my-command.md << 'EOF'
---
description: Brief description of what this does
argument-hint: [optional-arguments]
---

# My Command

Instructions for Claude when this command is invoked.

Use $ARGUMENTS to reference passed arguments.
Use $1, $2 for specific positional arguments.
EOF
```

### 3. Subagents (Ready to Invoke!)

**Location:** `.claude/agents/`

Subagents are configured and ready to use.

**Available Subagents:**
- `code-reviewer` - Security & quality review
- `test-writer` - Comprehensive test generation
- `doc-writer` - Technical documentation

**Using Subagents:**

```bash
# Natural language invocation
"Use the code-reviewer subagent to review api/tasks.py"
"Have the test-writer subagent create tests for tasks.py"
"Ask the doc-writer subagent to document the API"

# Claude may auto-invoke based on task
"I need a comprehensive code review"
→ Claude may automatically use code-reviewer subagent
```

**Managing Subagents:**

```bash
# Open subagent management
/agents

# Create new subagent (interactive)
/agents
→ Select "Create New Agent"
→ Follow prompts
```

**Creating Your Own:**

```bash
cat > .claude/agents/my-agent.md << 'EOF'
---
name: my-agent
description: Specialized in [specific domain]. Use for [specific tasks].
tools: Read, Write, Bash
model: inherit
---

# My Agent

You are a specialist in [domain].

[Detailed instructions for the subagent]
EOF
```

### 4. Hooks (Optional Configuration)

**Location:** `.claude/hooks/`

Hooks require configuration in your `~/.claude/settings.json` file.

**Available Hook Scripts:**
- `format-on-save.sh` - Auto-format after edits
- `block-dangerous.sh` - Prevent dangerous commands
- `log-bash-commands.sh` - Audit bash commands
- `run-tests-on-stop.sh` - Run tests when Claude finishes

**Setup Steps:**

1. **Make scripts executable:**
   ```bash
   chmod +x .claude/hooks/*.sh
   ```

2. **Configure in settings:**

   Edit or create `~/.claude/settings.json`:

   ```json
   {
     "hooks": {
       "PostToolUse": [
         {
           "matcher": "Edit|Write",
           "hooks": [
             {
               "type": "command",
               "command": "/full/path/to/advanced-claude-code/.claude/hooks/format-on-save.sh"
             }
           ]
         }
       ],
       "PreToolUse": [
         {
           "matcher": "Bash",
           "hooks": [
             {
               "type": "command",
               "command": "/full/path/to/advanced-claude-code/.claude/hooks/block-dangerous.sh"
             }
           ]
         }
       ],
       "Stop": [
         {
           "matcher": "",
           "hooks": [
             {
               "type": "command",
               "command": "/full/path/to/advanced-claude-code/.claude/hooks/run-tests-on-stop.sh"
             }
           ]
         }
       ]
     }
   }
   ```

3. **Test hooks:**
   ```bash
   # Edit a file to test format-on-save
   # Run a bash command to test dangerous command blocker
   # Let Claude finish to test the Stop hook
   ```

**Interactive Setup:**

```bash
/hooks
# Follow the prompts to configure hooks
```

**Important Notes:**
- Use absolute paths in hook configurations
- Test hooks individually before enabling all
- Hooks run for ALL Claude Code sessions (unless scoped)
- See `.claude/hooks/README.md` for detailed documentation

### 5. Plugins (Optional)

**Location:** `sample-plugin/`

This repository includes a sample plugin demonstrating bundling.

**Installing the Sample Plugin:**

```bash
/plugin add /full/path/to/advanced-claude-code/sample-plugin
```

**Verifying Installation:**

```bash
/plugin list
# Should show "task-management-toolkit"
```

**Using Plugin Features:**

Once installed, plugin features are available:
- Commands: `/api-spec`
- Skills: Auto-trigger as normal
- Agents: Invoke by name

**Managing Plugins:**

```bash
/plugin              # Interactive management
/plugin list         # Show installed
/plugin disable name # Disable temporarily
/plugin enable name  # Re-enable
/plugin remove name  # Uninstall
```

---

## Sample Application

### Running the Sample App

1. **Navigate to sample-app:**
   ```bash
   cd sample-app
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the API:**
   ```bash
   python api/tasks.py
   ```

4. **Access documentation:**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Running Tests

```bash
# From sample-app directory
pytest tests/

# With coverage
pytest tests/ --cov=api --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Exploring the Sample App

**Try these with Claude:**

```
# Review the code
/review sample-app/api/tasks.py

# Generate more tests
/test sample-app/api/tasks.py

# Create new endpoint
"Create a /users endpoint similar to tasks"

# Add features
"Add pagination to the tasks endpoint"
"Add search functionality"
"Add rate limiting"
```

---

## Verification

### Checklist: Verify Everything Works

Run through this checklist to ensure all features are working:

#### Skills ✓
- [ ] Ask Claude to create an API endpoint
- [ ] Verify skill mentions in Claude's response
- [ ] Check that patterns are applied

#### Slash Commands ✓
- [ ] Run `/help` - See available commands
- [ ] Run `/setup` - Get repository tour
- [ ] Run `/review [file]` - Get code review
- [ ] Create custom command and test it

#### Subagents ✓
- [ ] Invoke code-reviewer subagent
- [ ] Check response is from subagent (separate context)
- [ ] Try test-writer subagent
- [ ] Try doc-writer subagent

#### Hooks ✓ (if configured)
- [ ] Edit a file - Check if formatted
- [ ] Try dangerous command - Check if blocked
- [ ] Let Claude finish - Check if tests run
- [ ] Check bash audit log

#### Sample App ✓
- [ ] API starts successfully
- [ ] Can access Swagger docs
- [ ] Tests pass
- [ ] Can create/read/update/delete tasks

#### Plugin ✓ (if installed)
- [ ] Plugin shows in `/plugin list`
- [ ] Plugin commands available
- [ ] Plugin features work

---

## Troubleshooting

### Skills Not Triggering

**Issue:** Skills don't seem to activate

**Solutions:**
1. Check skill description is clear and specific
2. Try mentioning skill name explicitly
3. Verify `SKILL.md` has proper frontmatter
4. Ensure Claude Code version is 0.1.0+

**Debug:**
```bash
# Check skill file format
cat .claude/skills/api-endpoint/SKILL.md

# Try explicit mention
"Use the api-endpoint skill to create an endpoint"
```

### Slash Commands Not Found

**Issue:** Commands don't appear or aren't recognized

**Solutions:**
1. Verify files are in `.claude/commands/`
2. Check files have `.md` extension
3. Ensure frontmatter is valid
4. Restart Claude Code

**Debug:**
```bash
# List command files
ls -la .claude/commands/

# Check file format
cat .claude/commands/review.md
```

### Subagents Not Invoking

**Issue:** Subagent doesn't activate

**Solutions:**
1. Use explicit invocation: "Use [name] subagent to..."
2. Check agent file in `.claude/agents/`
3. Verify frontmatter format
4. Ensure description is clear

**Debug:**
```bash
# Open agent management
/agents

# Check agent file
cat .claude/agents/code-reviewer.md
```

### Hooks Not Running

**Issue:** Hooks don't execute

**Solutions:**
1. Check scripts are executable: `chmod +x .claude/hooks/*.sh`
2. Verify absolute paths in `~/.claude/settings.json`
3. Check JSON syntax is valid
4. Test script manually: `bash .claude/hooks/format-on-save.sh`
5. Check script has proper shebang: `#!/bin/bash`

**Debug:**
```bash
# Test script manually
echo '{"tool_input":{"file_path":"test.js"}}' | bash .claude/hooks/format-on-save.sh

# Check if settings file is valid JSON
cat ~/.claude/settings.json | python -m json.tool

# View hook execution logs (if enabled)
tail -f ~/.claude/bash-audit.log
```

### Sample App Issues

**Port Already in Use:**
```bash
# Find process using port
lsof -i :8000

# Kill it
kill -9 <PID>

# Or change port in tasks.py
```

**Dependencies Not Installing:**
```bash
# Upgrade pip
pip install --upgrade pip

# Try with verbose output
pip install -r requirements.txt -v

# Use virtual environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Tests Failing:**
```bash
# Ensure you're in sample-app directory
cd sample-app

# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run with verbose output
pytest tests/ -v

# Run specific test
pytest tests/test_tasks.py::TestCreateTask::test_create_task_success -v
```

### Plugin Issues

**Plugin Not Loading:**
```bash
# Check plugin.json is valid
cat sample-plugin/.claude-plugin/plugin.json | python -m json.tool

# Verify path is correct
/plugin add /absolute/path/to/sample-plugin

# Check plugins directory
ls -la ~/.claude/plugins/
```

**Plugin Features Not Available:**
```bash
# List installed plugins
/plugin list

# Check if enabled
# Disable and re-enable
/plugin disable task-management-toolkit
/plugin enable task-management-toolkit
```

---

## Advanced Configuration

### Project-Specific vs User-Global

**Project-specific (`.claude/`):**
- Shared with team via git
- Commands, agents, skills in project
- Great for team workflows

**User-global (`~/.claude/`):**
- Your personal setup
- Available across all projects
- Great for personal workflows

### Customization Tips

1. **Copy and modify** - Start with examples, adapt to your needs
2. **Start simple** - Add one feature at a time
3. **Test incrementally** - Verify each feature works
4. **Document for team** - Update README with your changes
5. **Version control** - Commit `.claude/` directory

### Performance Optimization

**Skills:**
- Keep descriptions concise (30-50 tokens)
- Use progressive disclosure (separate resources/)
- Only load what's needed

**Hooks:**
- Keep fast (< 1 second preferred)
- Use background processes for slow operations
- Don't block on long-running tasks

**Subagents:**
- Use for complex, isolated tasks only
- Remember separate context = higher token cost
- Good for parallel work

---

## Next Steps

### Learning Path

1. **Week 1: Basics**
   - Use slash commands
   - Let skills auto-trigger
   - Try invoking subagents

2. **Week 2: Customization**
   - Create custom slash command
   - Modify a skill
   - Configure basic hooks

3. **Week 3: Advanced**
   - Create custom skill
   - Build custom subagent
   - Set up complete hook workflow

4. **Week 4: Team Sharing**
   - Bundle features in plugin
   - Document team workflows
   - Share with colleagues

### Resources

- **Main README:** Complete presentation and reference
- **Claude Code Docs:** https://docs.claude.com/en/docs/claude-code
- **Skills Repo:** https://github.com/anthropics/skills
- **Community:** Share your examples and learn from others

### Getting Help

**In this repository:**
- Check [Troubleshooting](#troubleshooting) section
- Review `.claude/*/README.md` files
- Look at working examples

**External:**
- Claude Code documentation
- GitHub issues
- Community forums

---

## Contributing

Found an issue or have an improvement?

1. Open an issue describing the problem/suggestion
2. Submit a PR with fixes or new examples
3. Share your custom skills/commands/agents

We'd love to see what you build!

---

## Summary

You now have:

✅ Skills that auto-trigger for common patterns
✅ Slash commands for frequent workflows
✅ Subagents for specialized tasks
✅ Hooks for automation (optional)
✅ A sample app to experiment with
✅ A plugin example for bundling

**Start experimenting and see how these features enhance your workflow!**

For questions or feedback, open an issue in the repository.

Happy coding! 🚀
