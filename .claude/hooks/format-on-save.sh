#!/bin/bash

# format-on-save.sh
# Automatically formats code files after Edit or Write operations
# Usage: Configured as PostToolUse hook for Edit|Write matcher

# Read JSON input from stdin
input=$(cat)

# Extract file path from the tool input
file_path=$(echo "$input" | jq -r '.tool_input.file_path // empty')

# If no file path, exit successfully (nothing to format)
if [ -z "$file_path" ]; then
    exit 0
fi

# Check file extension and format accordingly
case "$file_path" in
    *.ts|*.tsx|*.js|*.jsx|*.json|*.md)
        # Check if prettier is available
        if command -v npx &> /dev/null; then
            npx prettier --write "$file_path" 2>/dev/null
        fi
        ;;
    *.py)
        # Format Python files with black if available
        if command -v black &> /dev/null; then
            black "$file_path" 2>/dev/null
        fi
        ;;
    *.go)
        # Format Go files with gofmt
        if command -v gofmt &> /dev/null; then
            gofmt -w "$file_path" 2>/dev/null
        fi
        ;;
    *)
        # Unknown file type, skip formatting
        ;;
esac

# Always exit successfully (don't block Claude)
exit 0
