# superagi/types/vector_store_types.py - Documentation

## File Metadata
- **Path**: `superagi/types/vector_store_types.py`
- **Type**: .py
- **Size**: 472 bytes
- **Lines**: 21
- **Words**: ~50
- **Last Modified**: See git history

---

## Original Source Code

```python
from enum import Enum


class VectorStoreType(Enum):
    REDIS = 'redis'
    PINECONE = 'pinecone'
    CHROMA = 'chroma'
    WEAVIATE = 'weaviate'
    QDRANT = 'qdrant'
    LANCEDB = 'LanceDB'

    @classmethod
    def get_vector_store_type(cls, store):
        store = store.upper()
        if store in cls.__members__:
            return cls[store]
        raise ValueError(f"{store} is not a valid vector store name.")

    def __str__(self):
        return self.value

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from enum import Enum`

### Classes

#### `VectorStoreType` (line 4)

No docstring

### Functions

#### `get_vector_store_type(cls, store)` (line 13)

No docstring

#### `__str__(self)` (line 19)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.types.vector_store_types import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.588807Z
