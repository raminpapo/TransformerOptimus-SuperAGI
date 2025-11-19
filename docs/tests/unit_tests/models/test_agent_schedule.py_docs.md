# tests/unit_tests/models/test_agent_schedule.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_agent_schedule.py`
- **Type**: .py
- **Size**: 880 bytes
- **Lines**: 24
- **Words**: ~91
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import create_autospec

from sqlalchemy.orm import Session
from superagi.models.agent_schedule import AgentSchedule

def test_find_by_agent_id():
    # Create a mock session
    session = create_autospec(Session)

    # Create a sample agent ID
    agent_id = 1

    # Create a mock agent schedule object to be returned by the session query
    mock_agent_schedule = AgentSchedule(id=1,agent_id=agent_id, start_time="2023-08-10 12:17:00", recurrence_interval="2 Minutes", expiry_runs=2)

    # Configure the session query to return the mock agent
    session.query.return_value.filter.return_value.first.return_value = mock_agent_schedule

    # Call the method under test
    agent_schedule = AgentSchedule.find_by_agent_id(session, agent_id)

    # Assert that the returned agent object matches the mock agent
    assert agent_schedule == mock_agent_schedule

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import create_autospec`
- `from sqlalchemy.orm import Session`
- `from superagi.models.agent_schedule import AgentSchedule`

### Functions

#### `test_find_by_agent_id()` (line 6)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_agent_schedule import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/agent_schedule.py](../superagi_models_agent_schedule.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.656190Z
