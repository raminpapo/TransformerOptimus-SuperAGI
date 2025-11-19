# tests/unit_tests/agent/test_output_handler.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/agent/test_output_handler.py`
- **Type**: .py
- **Size**: 6,183 bytes
- **Lines**: 155
- **Words**: ~426
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import Mock, patch, MagicMock

from superagi.agent.common_types import ToolExecutorResponse
from superagi.agent.output_handler import ToolOutputHandler, TaskOutputHandler, ReplaceTaskOutputHandler
from superagi.agent.output_parser import AgentSchemaOutputParser, AgentGPTAction
from superagi.agent.task_queue import TaskQueue
from superagi.agent.tool_executor import ToolExecutor
from superagi.helper.json_cleaner import JsonCleaner
from superagi.models.agent import Agent
from superagi.models.agent_execution_permission import AgentExecutionPermission
import numpy as np
from superagi.agent.output_handler import ToolOutputHandler


# Test for ToolOutputHandler
@patch.object(TaskQueue, 'complete_task')
@patch.object(TaskQueue, 'get_tasks')
@patch.object(TaskQueue, 'get_completed_tasks')
@patch.object(AgentSchemaOutputParser, 'parse')
def test_tool_output_handle(parse_mock, execute_mock, get_completed_tasks_mock, complete_task_mock):
    # Arrange
    agent_execution_id = 11
    agent_config = {"agent_id": 22, "permission_type": "unrestricted"}
    assistant_reply = '{"tool": {"name": "someAction", "args": ["arg1", "arg2"]}}'
    parse_mock.return_value = AgentGPTAction(name="someAction", args=["arg1", "arg2"])

    # Define what the mock response status should be
    execute_mock.return_value = Mock(status='PENDING', is_permission_required=False)

    handler = ToolOutputHandler(agent_execution_id, agent_config, [],None)

    # Mock session
    session_mock = MagicMock()
    session_mock.query.return_value.filter.return_value.first.return_value = Mock()
    handler._check_for_completion = Mock(return_value=Mock(status='PENDING', is_permission_required=False))
    handler.handle_tool_response = Mock(return_value=Mock(status='PENDING', is_permission_required=False))
    # Act
    response = handler.handle(session_mock, assistant_reply)

    # Assert
    assert response.status == "PENDING"
    parse_mock.assert_called_with(assistant_reply)
    assert session_mock.add.call_count == 2



@patch('superagi.agent.output_handler.TokenTextSplitter')
def test_add_text_to_memory(TokenTextSplitter_mock):
    # Arrange
    agent_execution_id = 1
    agent_config = {"agent_id": 2}
    tool_output_handler = ToolOutputHandler(agent_execution_id, agent_config,[], None)

    assistant_reply = '{"thoughts": {"text": "This is a task."}}'
    tool_response_result = '["Task completed."]'

    text_splitter_mock = MagicMock()
    TokenTextSplitter_mock.return_value = text_splitter_mock
    text_splitter_mock.split_text.return_value = ["This is a task.", "Task completed."]

    # Mock the VectorStore memory
    memory_mock = MagicMock()
    tool_output_handler.memory = memory_mock

    # Act
    tool_output_handler.add_text_to_memory(assistant_reply, tool_response_result)

    # Assert
    TokenTextSplitter_mock.assert_called_once_with(chunk_size=1024, chunk_overlap=10)
    text_splitter_mock.split_text.assert_called_once_with('This is a task.["Task completed."]')
    memory_mock.add_texts.assert_called_once_with(["This is a task.", "Task completed."], [{"agent_execution_id": agent_execution_id}, {"agent_execution_id": agent_execution_id}])  


@patch('superagi.models.agent_execution_permission.AgentExecutionPermission')
def test_tool_handler_check_permission_in_restricted_mode(op_mock):
    # Mock the session
    session_mock = MagicMock()

    # Arrange
    agent_execution_id = 1
    agent_config = {"agent_id": 2, "permission_type": "RESTRICTED"}
    assistant_reply = '{"tool": {"name": "someAction", "args": ["arg1", "arg2"]}}'
    op_mock.parse.return_value = AgentGPTAction(name="someAction", args=["arg1", "arg2"])
    tool = MagicMock()
    tool.name = "someAction"
    tool.permission_required = True
    handler = ToolOutputHandler(agent_execution_id, agent_config, [tool],None)

    # Act
    response = handler._check_permission_in_restricted_mode(session_mock, assistant_reply)

    # Assert
    assert response.is_permission_required
    assert response.status == "WAITING_FOR_PERMISSION"
    session_mock.add.assert_called_once()
    session_mock.commit.assert_called_once()


# Test for TaskOutputHandler
@patch.object(TaskQueue, 'add_task')
@patch.object(TaskQueue, 'get_tasks')
@patch.object(JsonCleaner, 'extract_json_array_section')
def test_task_output_handle_method(extract_json_array_section_mock, get_tasks_mock, add_task_mock):
    # Arrange
    agent_execution_id = 1
    agent_config = {"agent_id": 2}
    assistant_reply = '["task1", "task2", "task3"]'
    tasks = ["task1", "task2", "task3"]
    extract_json_array_section_mock.return_value = str(tasks)
    get_tasks_mock.return_value = tasks
    handler = TaskOutputHandler(agent_execution_id, agent_config)

    # Mock session
    session_mock = MagicMock()

    # Act
    response = handler.handle(session_mock, assistant_reply)

    # Assert
    extract_json_array_section_mock.assert_called_once_with(assistant_reply)
    assert add_task_mock.call_count == len(tasks)
    assert session_mock.add.call_count == len(tasks)
    get_tasks_mock.assert_called_once()
    assert response.status == "PENDING"


# Test for ReplaceTaskOutputHandler
@patch.object(TaskQueue, 'clear_tasks')
@patch.object(TaskQueue, 'add_task')
@patch.object(TaskQueue, 'get_tasks')
@patch.object(JsonCleaner, 'extract_json_array_section')
def test_handle_method(extract_json_array_section_mock, get_tasks_mock, add_task_mock, clear_tasks_mock):
    # Arrange
    agent_execution_id = 1
    agent_config = {}
    assistant_reply = '["task1", "task2", "task3"]'
    tasks = ["task1", "task2", "task3"]
    extract_json_array_section_mock.return_value = str(tasks)
    get_tasks_mock.return_value = tasks
    handler = ReplaceTaskOutputHandler(agent_execution_id, agent_config)

    # Mock session
    session_mock = MagicMock()

    # Act
    response = handler.handle(session_mock, assistant_reply)

    # Assert
    extract_json_array_section_mock.assert_called_once_with(assistant_reply)
    clear_tasks_mock.assert_called_once()
    assert add_task_mock.call_count == len(tasks)
    get_tasks_mock.assert_called_once()
    assert response.status == "PENDING"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **5** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import Mock, patch, MagicMock

from superagi.agent.common_types import ToolExecutorResponse
from superagi.agent.output_handler import ToolOutputHandler, TaskOutputHandler, ReplaceTaskOutputHandler
from superagi.agent.output_parser import AgentSchemaOutputParser, AgentGPTAction
from superagi.agent.task_queue import TaskQueue
from superagi.agent.tool_executor import ToolExecutor
from superagi.helper.json_cleaner import JsonCleaner
from superagi.models.agent import Agent
from superagi.models.agent_execution_permission import AgentExecutionPermission
import numpy as np
from superagi.agent.output_handler import ToolOutputHandler`

### Functions

#### `test_tool_output_handle(parse_mock, execute_mock, get_completed_tasks_mock, complete_task_mock)` (line 21)

No docstring

#### `test_add_text_to_memory(TokenTextSplitter_mock)` (line 49)

No docstring

#### `test_tool_handler_check_permission_in_restricted_mode(op_mock)` (line 76)

No docstring

#### `test_task_output_handle_method(extract_json_array_section_mock, get_tasks_mock, add_task_mock)` (line 104)

No docstring

#### `test_handle_method(extract_json_array_section_mock, get_tasks_mock, add_task_mock, clear_tasks_mock)` (line 133)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.agent.test_output_handler import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/agent/output_handler.py](../superagi_agent_output_handler.py_docs.md)
- [superagi/agent/common_types.py](../superagi_agent_common_types.py_docs.md)
- [superagi/agent/output_parser.py](../superagi_agent_output_parser.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/helper/json_cleaner.py](../superagi_helper_json_cleaner.py_docs.md)
- [superagi/agent/tool_executor.py](../superagi_agent_tool_executor.py_docs.md)
- [superagi/models/agent_execution_permission.py](../superagi_models_agent_execution_permission.py_docs.md)
- [superagi/agent/task_queue.py](../superagi_agent_task_queue.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.798172Z
