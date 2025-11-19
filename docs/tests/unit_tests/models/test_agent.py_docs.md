# tests/unit_tests/models/test_agent.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_agent.py`
- **Type**: .py
- **Size**: 1,669 bytes
- **Lines**: 54
- **Words**: ~198
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import create_autospec
from sqlalchemy.orm import Session
from superagi.models.agent import Agent
from unittest.mock import patch
  
def test_get_agent_from_id():
    # Create a mock session
    session = create_autospec(Session)

    # Create a sample agent ID
    agent_id = 1

    # Create a mock agent object to be returned by the session query
    mock_agent = Agent(id=agent_id, name="Test Agent", project_id=1, description="Agent for testing")

    # Configure the session query to return the mock agent
    session.query.return_value.filter.return_value.first.return_value = mock_agent

    # Call the method under test
    agent = Agent.get_agent_from_id(session, agent_id)

    # Assert that the returned agent object matches the mock agent
    assert agent == mock_agent


def test_get_active_agent_by_id():
    # Create a mock session
    session = create_autospec(Session)

    # Create a sample agent ID
    agent_id = 1

    # Create a mock agent object to be returned by the session query
    mock_agent = Agent(id=agent_id, name="Test Agent", project_id=1, description="Agent for testing",is_deleted=False)

    # Configure the session query to return the mock agent
    session.query.return_value.filter.return_value.first.return_value = mock_agent

    # Call the method under test
    agent = Agent.get_active_agent_by_id(session, agent_id)

    # Assert that the returned agent object matches the mock agent
    assert agent == mock_agent
    assert agent.is_deleted == False

def test_eval_tools_key():
    key = "tools"
    value = "[1, 2, 3]"

    result = Agent.eval_agent_config(key, value)

    assert result == [1, 2, 3]


```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import create_autospec`
- `from sqlalchemy.orm import Session`
- `from superagi.models.agent import Agent`
- `from unittest.mock import patch`

### Functions

#### `test_get_agent_from_id()` (line 6)

No docstring

#### `test_get_active_agent_by_id()` (line 26)

No docstring

#### `test_eval_tools_key()` (line 46)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_agent import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.657736Z
