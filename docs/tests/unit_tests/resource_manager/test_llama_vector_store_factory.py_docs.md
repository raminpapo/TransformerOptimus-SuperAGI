# tests/unit_tests/resource_manager/test_llama_vector_store_factory.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/resource_manager/test_llama_vector_store_factory.py`
- **Type**: .py
- **Size**: 1,334 bytes
- **Lines**: 32
- **Words**: ~95
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import patch

from llama_index.vector_stores import PineconeVectorStore, RedisVectorStore

from superagi.resource_manager.llama_vector_store_factory import LlamaVectorStoreFactory
from superagi.types.vector_store_types import VectorStoreType


def test_llama_vector_store_factory():
    # Mocking method arguments
    vector_store_name = VectorStoreType.PINECONE
    index_name = "test_index_name"
    factory = LlamaVectorStoreFactory(vector_store_name, index_name)

    # Test case for VectorStoreType.PINECONE
    with patch.object(PineconeVectorStore, "__init__", return_value=None):
        vector_store = factory.get_vector_store()
        assert isinstance(vector_store, PineconeVectorStore)

    # Test case for VectorStoreType.REDIS
    factory.vector_store_name = VectorStoreType.REDIS
    with patch.object(RedisVectorStore, "__init__", return_value=None), \
            patch('superagi.config.config.get_config', return_value=None):
        vector_store = factory.get_vector_store()
        assert isinstance(vector_store, RedisVectorStore)

    # Test case for unknown VectorStoreType
    factory.vector_store_name = "unknown"
    with pytest.raises(ValueError) as exc_info:
        factory.get_vector_store()
    assert str(exc_info.value) == "unknown vector store is not supported yet."
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import patch

from llama_index.vector_stores import PineconeVectorStore, RedisVectorStore

from superagi.resource_manager.llama_vector_store_factory import LlamaVectorStoreFactory
from superagi.types.vector_store_types import VectorStoreType


def test_llama_vector_store_factory`

### Functions

#### `test_llama_vector_store_factory()` (line 10)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.resource_manager.test_llama_vector_store_factory import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/types/vector_store_types.py](../superagi_types_vector_store_types.py_docs.md)
- [superagi/resource_manager/llama_vector_store_factory.py](../superagi_resource_manager_llama_vector_store_factory.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.619244Z
