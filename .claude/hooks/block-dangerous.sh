#!/bin/bash

# block-dangerous.sh
# Prevents execution of dangerous bash commands
# Usage: Configured as PreToolUse hook for Bash matcher

# Read JSON input from stdin
input=$(cat)

# Extract the bash command
command=$(echo "$input" | jq -r '.tool_input.command // empty')

# If no command, allow (nothing to check)
if [ -z "$command" ]; then
    exit 0
fi

# List of dangerous patterns to block
dangerous_patterns=(
    "rm -rf /"
    "rm -rf \*"
    "rm -rf ~"
    "DROP DATABASE"
    "DROP TABLE"
    "chmod -R 777"
    "chmod 777"
    "> /dev/sda"
    "dd if="
    "mkfs"
    "git push.*--force.*origin.*(main|master)"
    "git push -f.*origin.*(main|master)"
)

# Check each dangerous pattern
for pattern in "${dangerous_patterns[@]}"; do
    if echo "$command" | grep -qE "$pattern"; then
        echo "🚫 BLOCKED: Dangerous command detected!"
        echo "Pattern matched: $pattern"
        echo "Command: $command"
        echo ""
        echo "This command has been blocked for safety."
        echo "If you really need to run this, please do so manually outside Claude Code."
        exit 2  # Exit code 2 blocks the operation
    fi
done

# Additional checks for risky operations
if echo "$command" | grep -qE "sudo.*rm"; then
    echo "⚠️  WARNING: Detected 'sudo rm' command"
    echo "Command: $command"
    echo ""
    echo "This is blocked for safety. Review carefully before running manually."
    exit 2
fi

# Command is safe, allow execution
exit 0
