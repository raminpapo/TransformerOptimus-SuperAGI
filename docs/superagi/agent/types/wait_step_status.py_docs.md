# superagi/agent/types/wait_step_status.py - Documentation

## File Metadata
- **Path**: `superagi/agent/types/wait_step_status.py`
- **Type**: .py
- **Size**: 466 bytes
- **Lines**: 17
- **Words**: ~46
- **Last Modified**: See git history

---

## Original Source Code

```python
from enum import Enum


class AgentWorkflowStepWaitStatus(Enum):
    PENDING = 'PENDING'
    WAITING = 'WAITING'
    COMPLETED = 'COMPLETED'

    @classmethod
    def get_agent_workflow_step_wait_status(cls, store):
        if store is None:
            raise ValueError("Storage type cannot be None.")
        store = store.upper()
        if store in cls.__members__:
            return cls[store]
        raise ValueError(f"{store} is not a valid storage name.")

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from enum import Enum`

### Classes

#### `AgentWorkflowStepWaitStatus` (line 4)

No docstring

### Functions

#### `get_agent_workflow_step_wait_status(cls, store)` (line 10)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.agent.types.wait_step_status import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.408751Z
