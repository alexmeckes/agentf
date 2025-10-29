---
description: Comprehensive code review for security, performance, and best practices
argument-hint: [file-or-directory]
---

# Code Review

Perform a comprehensive code review on the specified files or recent changes.

**Focus Areas:**

1. **Security**
   - SQL injection risks
   - XSS vulnerabilities
   - Authentication/authorization issues
   - Hardcoded secrets
   - Input validation

2. **Performance**
   - N+1 query problems
   - Missing database indexes
   - Inefficient algorithms
   - Memory leaks
   - Blocking operations

3. **Best Practices**
   - Proper error handling
   - Clear naming conventions
   - Function complexity (< 50 lines)
   - DRY principle
   - Type safety
   - Documentation

4. **Testing**
   - Test coverage (> 80%)
   - Edge cases handled
   - Error cases tested

**Target:** $ARGUMENTS

Provide specific, actionable feedback with code examples showing both the problem and the recommended solution.

Categorize issues by severity:
- 🔴 Critical (security, data loss)
- 🟠 High (performance, logic errors)
- 🟡 Medium (code quality, missing tests)
- 🟢 Low (style, minor optimizations)

Also highlight good practices you observe.
