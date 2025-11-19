# tests/unit_tests/models/test_vector_db_configs.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_vector_db_configs.py`
- **Type**: .py
- **Size**: 1,613 bytes
- **Lines**: 33
- **Words**: ~75
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import Mock, patch
from superagi.models.vector_db_configs import VectordbConfigs

class TestVectordbConfigs(unittest.TestCase):
    def setUp(self):
        self.session_mock = Mock()
        self.vector_db_id_mock = 1
        self.db_creds_mock = {"key1": "value1", "key2": "value2"}

    @patch('superagi.models.vector_db_configs.VectordbConfigs')
    def test_get_vector_db_config_from_db_id(self, model_mock):
        vectordb_mock = Mock()
        vectordb_mock.key = "key1"
        vectordb_mock.value = "value1"
        self.session_mock.query().filter().all.return_value = [vectordb_mock]
        result = VectordbConfigs.get_vector_db_config_from_db_id(self.session_mock, self.vector_db_id_mock)
        self.assertEqual(result, {"key1": "value1"})

    @patch('superagi.models.vector_db_configs.VectordbConfigs')
    def test_add_vector_db_config(self, model_mock):
        VectordbConfigs.add_vector_db_config(self.session_mock, self.vector_db_id_mock, self.db_creds_mock)
        self.assertEqual(self.session_mock.add.call_count, len(self.db_creds_mock))
        self.assertTrue(self.session_mock.commit.called)
  
    @patch('superagi.models.vector_db_configs.VectordbConfigs')
    def test_delete_vector_db_configs(self, model_mock):
        VectordbConfigs.delete_vector_db_configs(self.session_mock, self.vector_db_id_mock)
        self.assertTrue(self.session_mock.query(model_mock).filter(model_mock.vector_db_id == self.vector_db_id_mock).delete.called)
        self.assertTrue(self.session_mock.commit.called)

if __name__ == '__main__':
    unittest.main()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import Mock, patch
from superagi.models.vector_db_configs import VectordbConfigs

class TestVectordbConfigs`

### Classes

#### `TestVectordbConfigs` (line 5)

No docstring

### Functions

#### `setUp(self)` (line 6)

No docstring

#### `test_get_vector_db_config_from_db_id(self, model_mock)` (line 12)

No docstring

#### `test_add_vector_db_config(self, model_mock)` (line 21)

No docstring

#### `test_delete_vector_db_configs(self, model_mock)` (line 27)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_vector_db_configs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/vector_db_configs.py](../superagi_models_vector_db_configs.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.669412Z
