# tests/unit_tests/agent/test_agent_prompt_template.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/agent/test_agent_prompt_template.py`
- **Type**: .py
- **Size**: 1,806 bytes
- **Lines**: 38
- **Words**: ~120
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import patch, mock_open

from superagi.agent.agent_prompt_template import AgentPromptTemplate
from superagi.helper.prompt_reader import PromptReader


@patch("builtins.open", new_callable=mock_open, read_data="test_prompt")
def test_get_super_agi_single_prompt(mock_file):
    expected_result = {"prompt": "test_prompt", "variables": ["goals", "instructions", "constraints", "tools"]}
    result = AgentPromptTemplate.get_super_agi_single_prompt()
    assert result == expected_result

@patch("builtins.open", new_callable=mock_open, read_data="test_prompt")
def test_start_task_based(mock_file):
    expected_result = {"prompt": "test_prompt", "variables": ["goals", "instructions"]}
    result = AgentPromptTemplate.start_task_based()
    assert result == expected_result

@patch("builtins.open", new_callable=mock_open, read_data="test_prompt")
def test_analyse_task(mock_file):
    expected_result = {"prompt": "test_prompt",
                       "variables": ["goals", "instructions", "tools", "current_task"]}
    result = AgentPromptTemplate.analyse_task()
    assert result == expected_result

@patch("builtins.open", new_callable=mock_open, read_data="test_prompt")
def test_create_tasks(mock_file):
    expected_result = {"prompt": "test_prompt", "variables": ["goals", "instructions", "last_task", "last_task_result", "pending_tasks"]}
    result = AgentPromptTemplate.create_tasks()
    assert result == expected_result

@patch("builtins.open", new_callable=mock_open, read_data="test_prompt")
def test_prioritize_tasks(mock_file):
    expected_result = {"prompt": "test_prompt", "variables": ["goals", "instructions", "last_task", "last_task_result", "pending_tasks"]}
    result = AgentPromptTemplate.prioritize_tasks()
    assert result == expected_result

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
from unittest.mock import patch, mock_open

from superagi.agent.agent_prompt_template import AgentPromptTemplate
from superagi.helper.prompt_reader import PromptReader`

### Functions

#### `test_get_super_agi_single_prompt(mock_file)` (line 9)

No docstring

#### `test_start_task_based(mock_file)` (line 15)

No docstring

#### `test_analyse_task(mock_file)` (line 21)

No docstring

#### `test_create_tasks(mock_file)` (line 28)

No docstring

#### `test_prioritize_tasks(mock_file)` (line 34)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.agent.test_agent_prompt_template import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/agent/agent_prompt_template.py](../superagi_agent_agent_prompt_template.py_docs.md)
- [superagi/helper/prompt_reader.py](../superagi_helper_prompt_reader.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.802321Z
