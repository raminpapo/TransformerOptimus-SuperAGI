# tests/unit_tests/vector_store/test_redis.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/vector_store/test_redis.py`
- **Type**: .py
- **Size**: 1,357 bytes
- **Lines**: 42
- **Words**: ~106
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import MagicMock, patch
import numpy as np
from superagi.vector_store.document import Document
from superagi.vector_store.redis import Redis


def test_escape_token():
    redis_object = Redis(None, None)
    escaped_token = redis_object.escape_token("An,example.<> string!")
    assert escaped_token == "An\\,example\\.\\<\\>\\ string\\!"

@patch('redis.Redis')
def test_add_texts(redis_mock):
    # Arrange
    mock_index = "mock_index"
    mock_embedding_model = MagicMock()
    redis_object = Redis(mock_index, mock_embedding_model)
    redis_object.build_redis_key = MagicMock(return_value="mock_key")
    texts = ["Hello", "World"]
    metadatas = [{"data": 1}, {"data": 2}]

    # Act
    redis_object.add_texts(texts, metadatas)

    # Assert
    assert redis_object.redis_client.pipeline().hset.call_count == len(texts)

@patch('redis.Redis')
def test_get_matching_text(redis_mock):
    # Arrange
    mock_index = "mock_index"
    redis_object = Redis(mock_index, None)
    redis_object.embedding_model = MagicMock()
    redis_object.embedding_model.get_embedding.return_value = np.array([0.1, 0.2, 0.3])
    query = "mock_query"

    # Act
    result = redis_object.get_matching_text(query, metadata={})

    # Assert
    redis_object.embedding_model.get_embedding.assert_called_once_with(query)
    assert "documents" in result
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import MagicMock, patch`
- `import numpy as np
from superagi.vector_store.document import Document
from superagi.vector_store.redis import Redis


def test_escape_token`

### Functions

#### `test_escape_token()` (line 7)

No docstring

#### `test_add_texts(redis_mock)` (line 13)

No docstring

#### `test_get_matching_text(redis_mock)` (line 29)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.vector_store.test_redis import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_store/document.py](../superagi_vector_store_document.py_docs.md)
- [superagi/vector_store/redis.py](../superagi_vector_store_redis.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.826428Z
