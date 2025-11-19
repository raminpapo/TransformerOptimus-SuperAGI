# superagi/controllers/types/models_types.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/types/models_types.py`
- **Type**: .py
- **Size**: 447 bytes
- **Lines**: 14
- **Words**: ~44
- **Last Modified**: See git history

---

## Original Source Code

```python
from enum import Enum

class ModelsTypes(Enum):
    MARKETPLACE = "Marketplace"
    CUSTOM = "Custom"

    @classmethod
    def get_models_types(cls, model_type):
        if model_type is None:
            raise ValueError("Queue status type cannot be None.")
        model_type = model_type.upper()
        if model_type in cls.__members__:
            return cls[model_type]
        raise ValueError(f"{model_type} is not a valid storage name.")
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

#### `ModelsTypes` (line 3)

No docstring

### Functions

#### `get_models_types(cls, model_type)` (line 8)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.types.models_types import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.557654Z
