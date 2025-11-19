# superagi/agent/task_queue.py - Documentation

## File Metadata
- **Path**: `superagi/agent/task_queue.py`
- **Type**: .py
- **Size**: 1,551 bytes
- **Lines**: 51
- **Words**: ~129
- **Last Modified**: See git history

---

## Original Source Code

```python
import json

import redis

from superagi.config.config import get_config

redis_url = get_config('REDIS_URL') or "localhost:6379"
"""TaskQueue manages current tasks and past tasks in Redis """
class TaskQueue:
    def __init__(self, queue_name: str):
        self.queue_name = queue_name + "_q"
        self.completed_tasks = queue_name + "_q_completed"
        self.db = redis.Redis.from_url("redis://" + redis_url + "/0", decode_responses=True)

    def add_task(self, task: str):
        self.db.lpush(self.queue_name, task)
        # print("Added task. New tasks:", str(self.get_tasks()))

    def complete_task(self, response):
        if len(self.get_tasks()) <= 0:
            return
        task = self.db.lpop(self.queue_name)
        self.db.lpush(self.completed_tasks, str({"task": task, "response": response}))

    def get_first_task(self):
        return self.db.lindex(self.queue_name, 0)

    def get_tasks(self):
        return self.db.lrange(self.queue_name, 0, -1)

    def get_completed_tasks(self):
        tasks = self.db.lrange(self.completed_tasks, 0, -1)
        return [eval(task) for task in tasks]

    def clear_tasks(self):
        self.db.delete(self.queue_name)

    def get_last_task_details(self):
        response = self.db.lindex(self.completed_tasks, 0)
        if response is None:
            return None

        return eval(response)

    def set_status(self, status):
        self.db.set(self.queue_name + "_status", status)

    def get_status(self):
        return self.db.get(self.queue_name + "_status")


```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **10** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json

import redis

from superagi.config.config import get_config

redis_url`

### Classes

#### `TaskQueue` (line 9)

No docstring

### Functions

#### `__init__(self, queue_name: str)` (line 10)

No docstring

#### `add_task(self, task: str)` (line 15)

No docstring

#### `complete_task(self, response)` (line 19)

No docstring

#### `get_first_task(self)` (line 25)

No docstring

#### `get_tasks(self)` (line 28)

No docstring

#### `get_completed_tasks(self)` (line 31)

No docstring

#### `clear_tasks(self)` (line 35)

No docstring

#### `get_last_task_details(self)` (line 38)

No docstring

#### `set_status(self, status)` (line 45)

No docstring

#### `get_status(self)` (line 48)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.agent.task_queue import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Uses `eval()` or `exec()` which can be a security risk if used with untrusted input.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.379089Z
