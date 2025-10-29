#!/bin/bash

# run-tests-on-stop.sh
# Automatically runs test suite when Claude finishes responding
# Usage: Configured as Stop hook

# Get the project directory
project_dir="${CLAUDE_PROJECT_DIR:-.}"

cd "$project_dir" || exit 0

# Detect project type and run appropriate tests
if [ -f "package.json" ]; then
    # Node.js project
    if grep -q '"test"' package.json; then
        echo "Running npm tests..."
        npm test 2>&1
    fi
elif [ -f "requirements.txt" ] || [ -f "pyproject.toml" ]; then
    # Python project
    if command -v pytest &> /dev/null; then
        echo "Running pytest..."
        pytest 2>&1
    elif command -v python &> /dev/null; then
        python -m pytest 2>&1
    fi
elif [ -f "go.mod" ]; then
    # Go project
    echo "Running go tests..."
    go test ./... 2>&1
elif [ -f "Cargo.toml" ]; then
    # Rust project
    echo "Running cargo tests..."
    cargo test 2>&1
else
    # Unknown project type, skip tests
    exit 0
fi

# Always exit successfully (don't block Claude)
exit 0
