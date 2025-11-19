# tests/unit_tests/models/test_agent_execution_feed.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_agent_execution_feed.py`
- **Type**: .py
- **Size**: 1,334 bytes
- **Lines**: 28
- **Words**: ~88
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import Mock, create_autospec
from sqlalchemy.orm import Session
from superagi.models.agent_execution_feed import AgentExecutionFeed


def test_get_last_tool_response():
    mock_session = create_autospec(Session)
    agent_execution_feed_1 = AgentExecutionFeed(id=1, agent_execution_id=2, feed="Tool test1", role='system')
    agent_execution_feed_2 = AgentExecutionFeed(id=2, agent_execution_id=2, feed="Tool test2", role='system')

    mock_session.query().filter().order_by().all.return_value = [agent_execution_feed_1, agent_execution_feed_2]

    result = AgentExecutionFeed.get_last_tool_response(mock_session, 2)

    assert result == agent_execution_feed_1.feed  # as agent_execution_feed_1 should be the latest based on created_at


def test_get_last_tool_response_with_tool_name():
    mock_session = create_autospec(Session)
    agent_execution_feed_1 = AgentExecutionFeed(id=1, agent_execution_id=2, feed="Tool test1", role='system')
    agent_execution_feed_2 = AgentExecutionFeed(id=2, agent_execution_id=2, feed="Tool test2", role='system')

    mock_session.query().filter().order_by().all.return_value = [agent_execution_feed_1, agent_execution_feed_2]

    result = AgentExecutionFeed.get_last_tool_response(mock_session, 2, "test2")
    assert result == agent_execution_feed_2.feed

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import Mock, create_autospec
from sqlalchemy.orm import Session
from superagi.models.agent_execution_feed import AgentExecutionFeed


def test_get_last_tool_response`

### Functions

#### `test_get_last_tool_response()` (line 7)

No docstring

#### `test_get_last_tool_response_with_tool_name()` (line 19)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_agent_execution_feed import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/agent_execution_feed.py](../superagi_models_agent_execution_feed.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.629534Z
