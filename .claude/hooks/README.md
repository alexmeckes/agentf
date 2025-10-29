# Claude Code Hooks Examples

This directory contains example hook scripts demonstrating various automation patterns.

## What Are Hooks?

Hooks are shell commands that execute automatically at specific points in Claude Code's lifecycle. They provide deterministic control over the development workflow.

## Available Hook Scripts

### 1. format-on-save.sh

**Purpose:** Automatically formats JavaScript/TypeScript files after editing

**Event:** PostToolUse
**Matcher:** Edit|Write
**Cost:** Low latency (~100-500ms)

**What it does:**
- Extracts file path from tool input
- Checks if file is JS/TS
- Runs Prettier to format
- Silent on success, shows errors if any

### 2. block-dangerous.sh

**Purpose:** Prevents destructive commands from executing

**Event:** PreToolUse
**Matcher:** Bash
**Cost:** Minimal (~10ms)

**What it does:**
- Checks bash commands before execution
- Blocks dangerous patterns:
  - `rm -rf /`
  - `DROP DATABASE`
  - `chmod -R 777`
  - Force pushes to main/master
- Exits with code 2 to block, 0 to allow

### 3. log-bash-commands.sh

**Purpose:** Creates audit trail of all bash commands

**Event:** PreToolUse
**Matcher:** Bash
**Cost:** Minimal (~5ms)

**What it does:**
- Logs every bash command to `~/.claude/bash-audit.log`
- Includes timestamp, command, and description
- Useful for debugging and understanding what Claude is doing

### 4. run-tests-on-stop.sh

**Purpose:** Automatically runs test suite when Claude finishes

**Event:** Stop
**Matcher:** (empty - matches all)
**Cost:** Varies based on test suite

**What it does:**
- Detects project type (npm, pytest, etc.)
- Runs appropriate test command
- Shows results to Claude for fixing failures

## Installation

### Option 1: Manual Configuration

Add to your `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/agentf/.claude/hooks/format-on-save.sh"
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
            "command": "/path/to/agentf/.claude/hooks/block-dangerous.sh"
          },
          {
            "type": "command",
            "command": "/path/to/agentf/.claude/hooks/log-bash-commands.sh"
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
            "command": "/path/to/agentf/.claude/hooks/run-tests-on-stop.sh"
          }
        ]
      }
    ]
  }
}
```

### Option 2: Interactive Setup

```bash
/hooks  # In Claude Code
# Follow the prompts to configure hooks
```

## Hook Development Tips

### 1. Reading Input

Hooks receive JSON via stdin:

```bash
#!/bin/bash
# Read the entire JSON input
input=$(cat)

# Parse with jq
file_path=$(echo "$input" | jq -r '.tool_input.file_path')
command=$(echo "$input" | jq -r '.tool_input.command')
```

### 2. Exit Codes

- `0` - Success, continue normally
- `2` - Block the action (PreToolUse only)
- Other - Error, show message to user

### 3. Environment Variables

Available in all hooks:
- `$CLAUDE_TOOL_NAME` - Name of tool being used
- `$CLAUDE_FILE_PATH` - File path (file operations)
- `$CLAUDE_PROJECT_DIR` - Current project directory

### 4. Performance Considerations

- Keep hooks fast (< 1 second preferred)
- Use background processes for slow operations
- Cache results when possible
- Fail gracefully

### 5. Debugging

Add logging to debug hooks:

```bash
#!/bin/bash
echo "Hook called: $(date)" >> /tmp/claude-hook-debug.log
echo "Input: $input" >> /tmp/claude-hook-debug.log
```

## Common Patterns

### Pattern 1: Conditional Formatting

Only format specific file types:

```bash
#!/bin/bash
file_path=$(jq -r '.tool_input.file_path')

case "$file_path" in
  *.ts|*.tsx|*.js|*.jsx)
    npx prettier --write "$file_path"
    ;;
  *.py)
    black "$file_path"
    ;;
  *.go)
    gofmt -w "$file_path"
    ;;
esac
```

### Pattern 2: Validation Gates

Ensure code meets standards before allowing edits:

```bash
#!/bin/bash
file_path=$(jq -r '.tool_input.file_path')

# Run linter
if ! eslint "$file_path" --quiet; then
  echo "ESLint errors found. Please fix before proceeding."
  exit 2  # Block the operation
fi

exit 0  # Allow the operation
```

### Pattern 3: Automatic Git Operations

Commit changes automatically:

```bash
#!/bin/bash
# On Stop event, commit if changes exist

if git diff --quiet; then
  exit 0  # No changes
fi

git add -A
git commit -m "Auto-commit: $(date)"
```

### Pattern 4: Context Management

Clean up before compaction:

```bash
#!/bin/bash
# On PreCompact event

# Remove temporary files
rm -f /tmp/claude-temp-*

# Clear caches
echo "Clearing caches before compaction"
```

## Best Practices

### DO

✅ Make hooks fast and efficient
✅ Fail gracefully with helpful error messages
✅ Log important operations for debugging
✅ Test hooks before deploying to team
✅ Document what each hook does
✅ Use exit code 2 for blocking operations
✅ Keep hook logic simple and focused

### DON'T

❌ Make hooks that take > 5 seconds
❌ Create hooks with side effects users don't expect
❌ Block operations without clear error messages
❌ Over-automate to the point of losing control
❌ Create circular dependencies between hooks
❌ Forget to handle error cases
❌ Make hooks that require user input

## Troubleshooting

### Hook Not Running

1. Check `~/.claude/settings.json` syntax
2. Verify file paths are absolute
3. Ensure script is executable: `chmod +x script.sh`
4. Check for errors: `bash -x script.sh`

### Hook Blocking Everything

1. Check exit codes in script
2. Verify matcher pattern is correct
3. Test script independently with sample input
4. Add debug logging to see what's happening

### Performance Issues

1. Profile hook execution time
2. Move slow operations to background
3. Consider using Stop event instead of PostToolUse
4. Cache expensive computations

## Examples in Action

### Example Session

```
User: "Fix the bug in tasks.py"

Claude: [Edits tasks.py]
  ↓
PostToolUse hook: format-on-save.sh
  → Runs prettier on tasks.py
  → File formatted automatically
  ↓
Claude: "I've fixed the bug..."
  ↓
Stop hook: run-tests-on-stop.sh
  → npm test runs automatically
  → Results shown to Claude
  → Claude fixes any test failures
```

### Real-World Team Setup

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {"type": "command", "command": "/team/hooks/format.sh"},
          {"type": "command", "command": "/team/hooks/lint.sh"}
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {"type": "command", "command": "/team/hooks/security-check.sh"}
        ]
      }
    ],
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          {"type": "command", "command": "/team/hooks/test-and-report.sh"}
        ]
      }
    ]
  }
}
```

## Contributing

Have a useful hook? Submit a PR with:
1. The hook script
2. Documentation in this README
3. Example configuration
4. Test cases

## Resources

- [Claude Code Hooks Documentation](https://docs.claude.com/en/docs/claude-code/hooks)
- [jq Manual](https://stedolan.github.io/jq/manual/) - For parsing JSON
- [Bash Scripting Guide](https://www.gnu.org/software/bash/manual/)
