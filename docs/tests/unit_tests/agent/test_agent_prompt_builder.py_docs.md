# tests/unit_tests/agent/test_agent_prompt_builder.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/agent/test_agent_prompt_builder.py`
- **Type**: .py
- **Size**: 3,928 bytes
- **Lines**: 85
- **Words**: ~279
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import Mock
from unittest.mock import patch

from superagi.agent.agent_prompt_builder import AgentPromptBuilder
from superagi.tools.base_tool import BaseTool


def test_add_list_items_to_string():
    items = ['item1', 'item2', 'item3']
    result = AgentPromptBuilder.add_list_items_to_string(items)
    assert result == '1. item1\n2. item2\n3. item3\n'


def test_clean_prompt():
    prompt = '   some   text  with    extra spaces     '
    result = AgentPromptBuilder.clean_prompt(prompt)
    assert result == 'some text with extra spaces'


@patch('superagi.agent.agent_prompt_builder.AgentPromptBuilder.add_list_items_to_string')
@patch('superagi.agent.agent_prompt_builder.AgentPromptBuilder.add_tools_to_prompt')
def test_replace_main_variables(mock_add_tools_to_prompt, mock_add_list_items_to_string):
    super_agi_prompt = "{goals} {instructions} {task_instructions} {constraints} {tools}"
    goals = ['goal1', 'goal2']
    instructions = ['instruction1']
    constraints = ['constraint1']
    tools = [Mock(spec=BaseTool)]

    # Mocking
    mock_add_list_items_to_string.side_effect = lambda x: ', '.join(x)
    mock_add_tools_to_prompt.return_value = 'tools_str'

    result = AgentPromptBuilder.replace_main_variables(super_agi_prompt, goals, instructions, constraints, tools)

    assert 'goal1, goal2 INSTRUCTION' in result
    assert 'instruction1' in result
    assert 'constraint1' in result


@patch('superagi.agent.agent_prompt_builder.TokenCounter.count_message_tokens')
def test_replace_task_based_variables(mock_count_message_tokens):
    super_agi_prompt = "{current_task} {last_task} {last_task_result} {pending_tasks} {completed_tasks} {task_history}"
    current_task = "task1"
    last_task = "task2"
    last_task_result = "result1"
    pending_tasks = ["task3", "task4"]
    completed_tasks = [{'task': 'task1', 'response': 'response1'}, {'task': 'task2', 'response': 'response2'}]
    token_limit = 2000

    # Mocking
    mock_count_message_tokens.return_value = 50

    result = AgentPromptBuilder.replace_task_based_variables(super_agi_prompt, current_task, last_task, last_task_result,
                                                             pending_tasks, completed_tasks, token_limit)

    expected_result = f"{current_task} {last_task} {last_task_result} {str(pending_tasks)} {str([x['task'] for x in completed_tasks])} \nTask: {completed_tasks[-1]['task']}\nResult: {completed_tasks[-1]['response']}\nTask: {completed_tasks[-2]['task']}\nResult: {completed_tasks[-2]['response']}\n"

    assert result == expected_result


@patch('superagi.agent.agent_prompt_builder.TokenCounter.count_message_tokens')
def test_replace_task_based_variables(mock_count_message_tokens):
    super_agi_prompt = "{current_task} {last_task} {last_task_result} {pending_tasks} {completed_tasks} {task_history}"
    current_task = "task1"
    last_task = "task2"
    last_task_result = "result1"
    pending_tasks = ["task3", "task4"]
    completed_tasks = [{'task': 'task1', 'response': 'response1'}, {'task': 'task2', 'response': 'response2'}]
    token_limit = 2000

    # Mocking
    mock_count_message_tokens.return_value = 50

    result = AgentPromptBuilder.replace_task_based_variables(super_agi_prompt, current_task, last_task, last_task_result,
                                                             pending_tasks, completed_tasks, token_limit)

    # expected_result = f"{current_task} {last_task} {last_task_result} {str(pending_tasks)} {str([x['task'] for x in reversed(completed_tasks)])} \nTask: {completed_tasks[-1]['task']}\nResult: {completed_tasks[-1]['response']}\nTask: {completed_tasks[-2]['task']}\nResult: {completed_tasks[-2]['response']}\n"

    assert "task1" in result
    assert "task2" in result
    assert "result1" in result
    assert "task3" in result
    assert "task3" in result
    assert "response1" in result
    assert "response2" in result
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **5** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import Mock`
- `from unittest.mock import patch`
- `from superagi.agent.agent_prompt_builder import AgentPromptBuilder`
- `from superagi.tools.base_tool import BaseTool`

### Functions

#### `test_add_list_items_to_string()` (line 8)

No docstring

#### `test_clean_prompt()` (line 14)

No docstring

#### `test_replace_main_variables(mock_add_tools_to_prompt, mock_add_list_items_to_string)` (line 22)

No docstring

#### `test_replace_task_based_variables(mock_count_message_tokens)` (line 41)

No docstring

#### `test_replace_task_based_variables(mock_count_message_tokens)` (line 62)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.agent.test_agent_prompt_builder import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/agent/agent_prompt_builder.py](../superagi_agent_agent_prompt_builder.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.800328Z
