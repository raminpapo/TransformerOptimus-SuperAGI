# tests/unit_tests/models/test_agent_workflow_step_tool.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_agent_workflow_step_tool.py`
- **Type**: .py
- **Size**: 1,787 bytes
- **Lines**: 45
- **Words**: ~95
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch, MagicMock
from sqlalchemy.orm import Session

from superagi.models.workflows.agent_workflow_step_tool import AgentWorkflowStepTool


@patch('sqlalchemy.orm.Session.query')
def test_find_by_id(mock_query):
    mock_query.return_value.filter.return_value.first.return_value = MagicMock(spec=AgentWorkflowStepTool)
    result = AgentWorkflowStepTool.find_by_id(Session(), 1)
    assert isinstance(result, AgentWorkflowStepTool)
@patch('sqlalchemy.orm.Session.add')
@patch('sqlalchemy.orm.Session.query')
def test_find_or_create_tool_new(mock_query, mock_add):
    mock_query.return_value.filter_by.return_value.first.return_value = None  # simulating tool doesn't exist
    session = MagicMock(spec=Session)
    session.query = mock_query
    tool = AgentWorkflowStepTool.find_or_create_tool(
        session=session,
        step_unique_id='test_step',
        tool_name='test_tool',
        input_instruction='test_input',
        output_instruction='test_output',
        history_enabled=False,
        completion_prompt='test_prompt'
    )
    assert tool.__class__ == AgentWorkflowStepTool

@patch('sqlalchemy.orm.Session.query')
def test_find_or_create_tool_exists(mock_query):
    mock_tool = MagicMock(spec=AgentWorkflowStepTool)
    mock_query.return_value.filter_by.return_value.first.return_value = mock_tool  # simulating tool already exists
    session = MagicMock(spec=Session)
    session.query = mock_query
    tool = AgentWorkflowStepTool.find_or_create_tool(
        session=session,
        step_unique_id='test_step',
        tool_name='test_tool',
        input_instruction='test_input',
        output_instruction='test_output',
        history_enabled=False,
        completion_prompt='test_prompt'
    )
    assert tool == mock_tool

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch, MagicMock`
- `from sqlalchemy.orm import Session`
- `from superagi.models.workflows.agent_workflow_step_tool import AgentWorkflowStepTool`

### Functions

#### `test_find_by_id(mock_query)` (line 8)

No docstring

#### `test_find_or_create_tool_new(mock_query, mock_add)` (line 14)

No docstring

#### `test_find_or_create_tool_exists(mock_query)` (line 30)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_agent_workflow_step_tool import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/workflows/agent_workflow_step_tool.py](../superagi_models_workflows_agent_workflow_step_tool.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.654464Z
