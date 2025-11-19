# superagi/types/queue_status.py - Documentation

## File Metadata
- **Path**: `superagi/types/queue_status.py`
- **Type**: .py
- **Size**: 442 bytes
- **Lines**: 17
- **Words**: ~47
- **Last Modified**: See git history

---

## Original Source Code

```python
from enum import Enum


class QueueStatus(Enum):
    INITIATED = 'INITIATED'
    PROCESSING = 'PROCESSING'
    COMPLETE = 'COMPLETE'

    @classmethod
    def get_queue_type(cls, store):
        if store is None:
            raise ValueError("Queue status type cannot be None.")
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

#### `QueueStatus` (line 4)

No docstring

### Functions

#### `get_queue_type(cls, store)` (line 10)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.types.queue_status import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.587260Z
