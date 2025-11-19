# superagi/agent/common_types.py - Documentation

## File Metadata
- **Path**: `superagi/agent/common_types.py`
- **Type**: .py
- **Size**: 279 bytes
- **Lines**: 15
- **Words**: ~30
- **Last Modified**: See git history

---

## Original Source Code

```python
from pydantic import BaseModel


class ToolExecutorResponse(BaseModel):
    status: str
    result: str = None
    retry: bool = False
    is_permission_required: bool = False
    permission_id: int = None


class TaskExecutorResponse(BaseModel):
    status: str
    retry: bool

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **0** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from pydantic import BaseModel`

### Classes

#### `ToolExecutorResponse` (line 4)

No docstring

#### `TaskExecutorResponse` (line 12)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.agent.common_types import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.404886Z
