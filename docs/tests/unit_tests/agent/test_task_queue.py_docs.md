# tests/unit_tests/agent/test_task_queue.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/agent/test_task_queue.py`
- **Type**: .py
- **Size**: 1,700 bytes
- **Lines**: 53
- **Words**: ~86
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import patch

from superagi.agent.task_queue import TaskQueue


class TaskQueueTests(unittest.TestCase):
    def setUp(self):
        self.queue_name = "test_queue"
        self.queue = TaskQueue(self.queue_name)

    @patch.object(TaskQueue, 'add_task')
    def test_add_task(self, mock_add_task):
        task = "Do something"
        self.queue.add_task(task)
        mock_add_task.assert_called_with(task)

    @patch.object(TaskQueue, 'complete_task')
    def test_complete_task(self, mock_complete_task):
        task = "Do something"
        response = "Task completed"
        self.queue.complete_task(response)
        mock_complete_task.assert_called_with(response)

    @patch.object(TaskQueue, 'get_first_task')
    def test_get_first_task(self, mock_get_first_task):
        self.queue.get_first_task()
        mock_get_first_task.assert_called()

    @patch.object(TaskQueue, 'get_tasks')
    def test_get_tasks(self, mock_get_tasks):
        self.queue.get_tasks()
        mock_get_tasks.assert_called()

    @patch.object(TaskQueue, 'get_completed_tasks')
    def test_get_completed_tasks(self, mock_get_completed_tasks):
        self.queue.get_completed_tasks()
        mock_get_completed_tasks.assert_called()

    @patch.object(TaskQueue, 'clear_tasks')
    def test_clear_tasks(self, mock_clear_tasks):
        self.queue.clear_tasks()
        mock_clear_tasks.assert_called()

    @patch.object(TaskQueue, 'get_last_task_details')
    def test_get_last_task_details(self, mock_get_last_task_details):
        self.queue.get_last_task_details()
        mock_get_last_task_details.assert_called()


if __name__ == '__main__':
    unittest.main()

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **8** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import patch

from superagi.agent.task_queue import TaskQueue


class TaskQueueTests`

### Classes

#### `TaskQueueTests` (line 7)

No docstring

### Functions

#### `setUp(self)` (line 8)

No docstring

#### `test_add_task(self, mock_add_task)` (line 13)

No docstring

#### `test_complete_task(self, mock_complete_task)` (line 19)

No docstring

#### `test_get_first_task(self, mock_get_first_task)` (line 26)

No docstring

#### `test_get_tasks(self, mock_get_tasks)` (line 31)

No docstring

#### `test_get_completed_tasks(self, mock_get_completed_tasks)` (line 36)

No docstring

#### `test_clear_tasks(self, mock_clear_tasks)` (line 41)

No docstring

#### `test_get_last_task_details(self, mock_get_last_task_details)` (line 46)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.agent.test_task_queue import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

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

**Generated**: 2025-11-19T02:09:30.786365Z
