# tests/unit_tests/models/test_call_logs.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_call_logs.py`
- **Type**: .py
- **Size**: 1,889 bytes
- **Lines**: 44
- **Words**: ~110
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import MagicMock
from superagi.models.call_logs import CallLogs

@pytest.fixture
def mock_session():
    session = MagicMock()
    session.query.return_value.filter.return_value.first.return_value = None
    return session

@pytest.mark.parametrize("agent_execution_name, agent_id, tokens_consumed, tool_used, model, org_id",
                         [("example_execution", 1, 1, "Test Tool", "Test Model", 1)])
def test_create_call_logs(mock_session, agent_execution_name, agent_id, tokens_consumed, tool_used, model, org_id):
    # Arrange
    call_log = CallLogs(agent_execution_name=agent_execution_name,
                        agent_id=agent_id,
                        tokens_consumed=tokens_consumed,
                        tool_used=tool_used,
                        model=model,
                        org_id=org_id)
    # Act
    mock_session.add(call_log)

    # Assert
    mock_session.add.assert_called_once_with(call_log)

@pytest.mark.parametrize("agent_execution_name, agent_id, tokens_consumed, tool_used, model, org_id",
                         [("example_execution", 1, 1, "Test Tool", "Test Model", 1)])
def test_repr_method_call_logs(mock_session, agent_execution_name, agent_id, tokens_consumed, tool_used, model, org_id):
    # Arrange
    call_log = CallLogs(agent_execution_name=agent_execution_name,
                        agent_id=agent_id,
                        tokens_consumed=tokens_consumed,
                        tool_used=tool_used,
                        model=model,
                        org_id=org_id)

    # Act
    result = repr(call_log)

    # Assert
    assert result == (f"CallLogs(id=None, agent_execution_name={agent_execution_name}, "
                      f"agent_id={agent_id}, tokens_consumed={tokens_consumed}, "
                      f"tool_used={tool_used}, model={model}, org_id={org_id})")
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import MagicMock
from superagi.models.call_logs import CallLogs`

### Functions

#### `mock_session()` (line 6)

No docstring

#### `test_create_call_logs(mock_session, agent_execution_name, agent_id, tokens_consumed, tool_used, model, org_id)` (line 13)

No docstring

#### `test_repr_method_call_logs(mock_session, agent_execution_name, agent_id, tokens_consumed, tool_used, model, org_id)` (line 29)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_call_logs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/call_logs.py](../superagi_models_call_logs.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.667094Z
