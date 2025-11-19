# tests/unit_tests/controllers/test_agent_execution.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/controllers/test_agent_execution.py`
- **Type**: .py
- **Size**: 2,145 bytes
- **Lines**: 48
- **Words**: ~163
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch
from unittest import mock
import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.agent_schedule import AgentSchedule
from datetime import datetime

client = TestClient(app)

@pytest.fixture
def mock_patch_schedule_input():
    return {
        "agent_id": 1,
        "start_time": "2023-02-02 01:00:00",
        "recurrence_interval": "2 Hours",
        "expiry_date": "2023-12-30 01:00:00",
        "expiry_runs": -1
    }

@pytest.fixture
def mock_schedule():
    # Mock schedule data for testing
    return AgentSchedule(id=1, agent_id=1, status="SCHEDULED")

# An agent is already scheduled and is simply being updated, we assert for the updated values here
def test_schedule_existing_agent_already_scheduled(mock_patch_schedule_input, mock_schedule):
    with patch('superagi.controllers.agent_execution.db') as mock_db:
        mock_db.session.query.return_value.filter.return_value.first.return_value = mock_schedule 

        response = client.post("agentexecutions/schedule", json=mock_patch_schedule_input)

        assert response.status_code == 201
        assert mock_schedule.start_time == datetime.strptime(mock_patch_schedule_input['start_time'], '%Y-%m-%d %H:%M:%S')
        assert mock_schedule.recurrence_interval == mock_patch_schedule_input['recurrence_interval']
        assert mock_schedule.expiry_date == datetime.strptime(mock_patch_schedule_input['expiry_date'], '%Y-%m-%d %H:%M:%S')
        assert mock_schedule.expiry_runs == mock_patch_schedule_input['expiry_runs']

# The agent isn't scheduled yet and we are scheduling it, we simply assert for a 201 status code and non-null schedule id.
def test_schedule_existing_agent_new_schedule(mock_patch_schedule_input, mock_schedule):
    with patch('superagi.controllers.agent_execution.db') as mock_db:
        mock_db.session.query.return_value.filter.return_value.first.return_value = mock_schedule

        response = client.post("agentexecutions/schedule", json=mock_patch_schedule_input)

        assert response.status_code == 201
        assert response.json()["schedule_id"] is not None
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **4** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch`
- `from unittest import mock`
- `import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.agent_schedule import AgentSchedule
from datetime import datetime

client`

### Functions

#### `mock_patch_schedule_input()` (line 13)

No docstring

#### `mock_schedule()` (line 23)

No docstring

#### `test_schedule_existing_agent_already_scheduled(mock_patch_schedule_input, mock_schedule)` (line 28)

No docstring

#### `test_schedule_existing_agent_new_schedule(mock_patch_schedule_input, mock_schedule)` (line 41)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.controllers.test_agent_execution import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [main.py](../main.py_docs.md)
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

**Generated**: 2025-11-19T02:09:30.843094Z
