---
description: Generate comprehensive test suite with unit, integration, and edge case tests
argument-hint: [file-to-test]
---

# Test Generation

Generate a comprehensive test suite for the specified code.

**Target:** $ARGUMENTS

**Requirements:**

1. **Unit Tests**
   - Test individual functions in isolation
   - Mock external dependencies
   - Fast execution (< 10ms each)
   - Clear, descriptive names

2. **Integration Tests**
   - Test components working together
   - Real database interactions (test DB)
   - API endpoint flows

3. **Edge Cases**
   - Empty inputs ([], "", None/null)
   - Boundary values (0, 1, max)
   - Invalid types
   - Concurrent access
   - Error conditions

4. **Test Quality**
   - Aim for >80% code coverage
   - Follow Arrange-Act-Assert pattern
   - Use appropriate fixtures/mocks
   - Test both success and failure cases

**Testing Frameworks:**
- Python: pytest with pytest-asyncio
- JavaScript: Jest or Vitest
- React: React Testing Library
- Go: standard testing package

**Deliverables:**
1. Complete test file with all tests
2. Test summary showing coverage areas
3. Instructions for running tests
4. Any required test fixtures or mocks

Ensure all tests are runnable and include proper setup/teardown.
