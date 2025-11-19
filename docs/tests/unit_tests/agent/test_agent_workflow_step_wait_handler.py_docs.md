# tests/unit_tests/agent/test_agent_workflow_step_wait_handler.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/agent/test_agent_workflow_step_wait_handler.py`
- **Type**: .py
- **Size**: 2,495 bytes
- **Lines**: 67
- **Words**: ~146
- **Last Modified**: See git history

---

## Original Source Code

```python
from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest

from superagi.models.agent_execution import AgentExecution
from superagi.models.workflows.agent_workflow_step import AgentWorkflowStep
from superagi.agent.agent_workflow_step_wait_handler import AgentWaitStepHandler


# Mock datetime.now() for testing
@pytest.fixture
def mock_datetime_now():
    return datetime(2023, 9, 6, 12, 0, 0)


@pytest.fixture(autouse=True)
def mock_datetime_now_fixture(monkeypatch, mock_datetime_now):
    monkeypatch.setattr("superagi.agent.agent_workflow_step_wait_handler.datetime",
                        MagicMock(now=MagicMock(return_value=mock_datetime_now)))

# Test cases
@patch.object(AgentExecution, 'get_agent_execution_from_id')
@patch.object(AgentWorkflowStep, 'find_by_id')
@patch.object(AgentWorkflowStep, 'fetch_next_step')
def test_handle_next_step_complete(mock_fetch_next_step, mock_find_by_id, mock_get_agent_execution_from_id, mock_datetime_now_fixture):
    mock_session = MagicMock()
    mock_agent_execution = MagicMock(current_agent_step_id=1, status="WAIT_STEP")

    mock_get_agent_execution_from_id.return_value = mock_agent_execution
    mock_find_by_id.return_value = MagicMock()

    mock_next_step = MagicMock(id=2)
    mock_next_step.__str__.return_value = "COMPLETE"
    mock_fetch_next_step.return_value = mock_next_step

    handler = AgentWaitStepHandler(mock_session, 1, 2)

    handler.handle_next_step()

    # Assertions
    assert mock_agent_execution.current_agent_step_id == -1
    assert mock_agent_execution.status == "COMPLETED"
    mock_session.commit.assert_called_once()


# Test cases
@patch.object(AgentExecution, 'get_agent_execution_from_id')
@patch.object(AgentWorkflowStep, 'find_by_id')
@patch.object(AgentWorkflowStep, 'fetch_next_step')
def test_execute_step(mock_fetch_next_step, mock_find_by_id, mock_get_agent_execution_from_id):
    mock_session = MagicMock()
    mock_agent_execution = MagicMock(current_agent_step_id=1, status="WAIT_STEP")
    mock_step_wait = MagicMock(status="WAITING")

    mock_get_agent_execution_from_id.return_value = mock_agent_execution
    mock_find_by_id.return_value = mock_step_wait
    mock_fetch_next_step.return_value = MagicMock()

    handler = AgentWaitStepHandler(mock_session, 1, 2)

    handler.execute_step()

    # Assertions
    assert mock_step_wait.status == "WAITING"
    assert mock_agent_execution.status == "WAIT_STEP"
    mock_session.commit.assert_called_once()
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

- `from datetime import datetime`
- `from unittest.mock import MagicMock, patch`
- `import pytest

from superagi.models.agent_execution import AgentExecution
from superagi.models.workflows.agent_workflow_step import AgentWorkflowStep
from superagi.agent.agent_workflow_step_wait_handler import AgentWaitStepHandler`

### Functions

#### `mock_datetime_now()` (line 13)

No docstring

#### `mock_datetime_now_fixture(monkeypatch, mock_datetime_now)` (line 18)

No docstring

#### `test_handle_next_step_complete(mock_fetch_next_step, mock_find_by_id, mock_get_agent_execution_from_id, mock_datetime_now_fixture)` (line 26)

No docstring

#### `test_execute_step(mock_fetch_next_step, mock_find_by_id, mock_get_agent_execution_from_id)` (line 51)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.agent.test_agent_workflow_step_wait_handler import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/agent/agent_workflow_step_wait_handler.py](../superagi_agent_agent_workflow_step_wait_handler.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/workflows/agent_workflow_step.py](../superagi_models_workflows_agent_workflow_step.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.793372Z
