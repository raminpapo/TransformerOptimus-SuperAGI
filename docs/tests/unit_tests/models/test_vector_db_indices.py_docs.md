# tests/unit_tests/models/test_vector_db_indices.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_vector_db_indices.py`
- **Type**: .py
- **Size**: 1,712 bytes
- **Lines**: 39
- **Words**: ~66
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import Mock, MagicMock, call
from superagi.models.vector_db_indices import VectordbIndices

class TestVectordbIndices(unittest.TestCase):
    def setUp(self):
        self.mock_session = Mock()
        self.query_mock = self.mock_session.query.return_value
        self.filter_mock = self.query_mock.filter.return_value

    def test_get_vector_index_from_id(self):
        VectordbIndices.get_vector_index_from_id(self.mock_session, 1)
        self.mock_session.query.assert_called_with(VectordbIndices)
        self.filter_mock.first.assert_called_once()

    def test_get_vector_indices_from_vectordb(self):
        VectordbIndices.get_vector_indices_from_vectordb(self.mock_session, 1)
        self.mock_session.query.assert_called_with(VectordbIndices)
        self.filter_mock.all.assert_called_once()

    def test_delete_vector_db_index(self):
        VectordbIndices.delete_vector_db_index(self.mock_session, 1)
        self.mock_session.query.assert_called_with(VectordbIndices)
        self.filter_mock.delete.assert_called_once()
        self.mock_session.commit.assert_called_once()

    def test_add_vector_index(self):
        VectordbIndices.add_vector_index(self.mock_session, 'test', 1, 100, 'active')
        self.mock_session.add.assert_called_once()
        self.mock_session.commit.assert_called_once()

    def test_update_vector_index_state(self):
        VectordbIndices.update_vector_index_state(self.mock_session, 1, 'inactive')
        self.mock_session.query.assert_called_with(VectordbIndices)
        self.filter_mock.first.assert_called_once()
        self.mock_session.commit.assert_called_once()

if __name__ == '__main__':
    unittest.main()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import Mock, MagicMock, call
from superagi.models.vector_db_indices import VectordbIndices

class TestVectordbIndices`

### Classes

#### `TestVectordbIndices` (line 5)

No docstring

### Functions

#### `setUp(self)` (line 6)

No docstring

#### `test_get_vector_index_from_id(self)` (line 11)

No docstring

#### `test_get_vector_indices_from_vectordb(self)` (line 16)

No docstring

#### `test_delete_vector_db_index(self)` (line 21)

No docstring

#### `test_add_vector_index(self)` (line 27)

No docstring

#### `test_update_vector_index_state(self)` (line 32)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_vector_db_indices import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/vector_db_indices.py](../superagi_models_vector_db_indices.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.659411Z
