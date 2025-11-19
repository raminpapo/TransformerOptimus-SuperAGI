# tests/unit_tests/models/test_knowledge_configs.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_knowledge_configs.py`
- **Type**: .py
- **Size**: 1,811 bytes
- **Lines**: 47
- **Words**: ~102
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import Mock, patch, MagicMock
from sqlalchemy.orm.session import Session

from superagi.models.knowledge_configs import KnowledgeConfigs

class TestKnowledgeConfigs(unittest.TestCase):

    def setUp(self):
        self.session = Mock(spec=Session)
        self.knowledge_id = 1
        self.test_configs = {'key1': 'value1', 'key2': 'value2'}

    @patch('requests.get')
    def test_fetch_knowledge_config_details_marketplace(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{'key': 'key1', 'value': 'value1'}, {'key': 'key2', 'value': 'value2'}]
        mock_get.return_value = mock_response

        configs = KnowledgeConfigs.fetch_knowledge_config_details_marketplace(self.knowledge_id)
        self.assertEqual(configs, self.test_configs)

    def test_add_update_knowledge_config(self):
        KnowledgeConfigs.add_update_knowledge_config(self.session, self.knowledge_id, self.test_configs)
        self.session.add.assert_called()
        self.session.commit.assert_called()

    def test_get_knowledge_config_from_knowledge_id(self):
        test_obj = Mock()
        test_obj.key = "key1"
        test_obj.value = "value1"
        self.session.query.return_value.filter.return_value.all.return_value = [test_obj]
        configs = KnowledgeConfigs.get_knowledge_config_from_knowledge_id(self.session, self.knowledge_id)
        self.assertEqual(configs, {"key1": "value1"})

    def test_delete_knowledge_config(self):
        KnowledgeConfigs.delete_knowledge_config(self.session, self.knowledge_id)
        self.session.query.assert_called()
        self.session.commit.assert_called()

    def tearDown(self):
        pass
    
    
if __name__ == "__main__":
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
from unittest.mock import Mock, patch, MagicMock
from sqlalchemy.orm.session import Session

from superagi.models.knowledge_configs import KnowledgeConfigs

class TestKnowledgeConfigs`

### Classes

#### `TestKnowledgeConfigs` (line 7)

No docstring

### Functions

#### `setUp(self)` (line 9)

No docstring

#### `test_fetch_knowledge_config_details_marketplace(self, mock_get)` (line 15)

No docstring

#### `test_add_update_knowledge_config(self)` (line 24)

No docstring

#### `test_get_knowledge_config_from_knowledge_id(self)` (line 29)

No docstring

#### `test_delete_knowledge_config(self)` (line 37)

No docstring

#### `tearDown(self)` (line 42)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_knowledge_configs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/knowledge_configs.py](../superagi_models_knowledge_configs.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.648744Z
