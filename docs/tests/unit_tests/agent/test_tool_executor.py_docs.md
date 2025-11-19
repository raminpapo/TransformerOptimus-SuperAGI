# tests/unit_tests/agent/test_tool_executor.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/agent/test_tool_executor.py`
- **Type**: .py
- **Size**: 1,914 bytes
- **Lines**: 57
- **Words**: ~166
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import Mock, patch

from pydantic import ValidationError

from superagi.agent.common_types import ToolExecutorResponse
from superagi.agent.tool_executor import ToolExecutor

class MockTool:
    def __init__(self, name):
        self.name = name

    def execute(self, args):
        return self.name

@pytest.fixture
def mock_tools():
    return [MockTool(name=f'tool{i}') for i in range(5)]

@pytest.fixture
def executor(mock_tools):
    return ToolExecutor(organisation_id=1, agent_id=1, tools=mock_tools, agent_execution_id=1)

def test_tool_executor_finish(executor):
    res = executor.execute(None, 'finish', {})
    assert res.status == 'COMPLETE'
    assert res.result == ''

@patch('superagi.agent.tool_executor.EventHandler')
def test_tool_executor_success(mock_event_handler, executor, mock_tools):
    for i, tool in enumerate(mock_tools):
        res = executor.execute(None, f'tool{i}', {'agent_execution_id': 1})
        assert res.status == 'SUCCESS'
        assert res.result == f'Tool {tool.name} returned: {tool.name}'
        assert res.retry == False

@patch('superagi.agent.tool_executor.EventHandler')
def test_tool_executor_generic_error(mock_event_handler, executor):
    tool = MockTool('error_tool')
    tool.execute = Mock(side_effect=Exception('generic error'))
    executor.tools.append(tool)

    res = executor.execute(None, 'error_tool', {})
    assert res.status == 'ERROR'
    assert 'Error1: generic error' in res.result
    assert res.retry == True

def test_tool_executor_unknown_tool(executor):
    res = executor.execute(None, 'unknown_tool', {})
    assert res.status == 'ERROR'
    assert "Unknown tool 'unknown_tool'" in res.result
    assert res.retry == True

def test_clean_tool_args(executor):
    args = {"arg1": {"value": 1}, "arg2": 2}
    clean_args = executor.clean_tool_args(args)
    assert clean_args == {"arg1": 1, "arg2": 2}
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **9** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import Mock, patch

from pydantic import ValidationError

from superagi.agent.common_types import ToolExecutorResponse
from superagi.agent.tool_executor import ToolExecutor

class MockTool`

### Classes

#### `MockTool` (line 9)

No docstring

### Functions

#### `__init__(self, name)` (line 10)

No docstring

#### `execute(self, args)` (line 13)

No docstring

#### `mock_tools()` (line 17)

No docstring

#### `executor(mock_tools)` (line 21)

No docstring

#### `test_tool_executor_finish(executor)` (line 24)

No docstring

#### `test_tool_executor_success(mock_event_handler, executor, mock_tools)` (line 30)

No docstring

#### `test_tool_executor_generic_error(mock_event_handler, executor)` (line 38)

No docstring

#### `test_tool_executor_unknown_tool(executor)` (line 48)

No docstring

#### `test_clean_tool_args(executor)` (line 54)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.agent.test_tool_executor import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/agent/common_types.py](../superagi_agent_common_types.py_docs.md)
- [superagi/agent/tool_executor.py](../superagi_agent_tool_executor.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.795571Z
