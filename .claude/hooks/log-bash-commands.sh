#!/bin/bash

# log-bash-commands.sh
# Logs all bash commands to an audit file
# Usage: Configured as PreToolUse hook for Bash matcher

# Read JSON input from stdin
input=$(cat)

# Extract command and description
command=$(echo "$input" | jq -r '.tool_input.command // empty')
description=$(echo "$input" | jq -r '.tool_input.description // "No description"')

# Log file location
log_file="$HOME/.claude/bash-audit.log"

# Ensure log directory exists
mkdir -p "$(dirname "$log_file")"

# Log the command with timestamp
timestamp=$(date '+%Y-%m-%d %H:%M:%S')
echo "[$timestamp] $description" >> "$log_file"
echo "  Command: $command" >> "$log_file"
echo "" >> "$log_file"

# Always allow the command to proceed
exit 0
