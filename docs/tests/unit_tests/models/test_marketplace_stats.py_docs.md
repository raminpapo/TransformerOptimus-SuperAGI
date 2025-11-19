# tests/unit_tests/models/test_marketplace_stats.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_marketplace_stats.py`
- **Type**: .py
- **Size**: 1,566 bytes
- **Lines**: 45
- **Words**: ~90
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import patch, MagicMock
from sqlalchemy.orm import Session
from superagi.models.marketplace_stats import MarketPlaceStats

class TestMarketPlaceStats(unittest.TestCase):

    @patch('requests.get')
    def test_get_knowledge_installation_number(self, mock_get):
        test_json = {'download_count':123}
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = test_json
        mock_get.return_value = mock_response

        result = MarketPlaceStats.get_knowledge_installation_number(1)
        self.assertEqual(result, test_json)

    @patch('requests.get')
    def test_get_knowledge_installation_number_status_not_200(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        result = MarketPlaceStats.get_knowledge_installation_number(1)
        self.assertEqual(result, [])

    @patch('sqlalchemy.orm.Session')
    def test_update_knowledge_install_number_existing(self, mock_session):
        instance = MagicMock()
        instance.value = '5'
        mock_query = MagicMock()
        mock_query.filter.return_value.first.return_value = instance
        mock_session.query.return_value = mock_query

        MarketPlaceStats.update_knowledge_install_number(mock_session, 1, 10)

        self.assertEqual(instance.value, "10")

        mock_query.filter.assert_called()
        mock_session.commit.assert_called()
        
if __name__ == '__main__':
    unittest.main()

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import patch, MagicMock
from sqlalchemy.orm import Session
from superagi.models.marketplace_stats import MarketPlaceStats

class TestMarketPlaceStats`

### Classes

#### `TestMarketPlaceStats` (line 6)

No docstring

### Functions

#### `test_get_knowledge_installation_number(self, mock_get)` (line 9)

No docstring

#### `test_get_knowledge_installation_number_status_not_200(self, mock_get)` (line 20)

No docstring

#### `test_update_knowledge_install_number_existing(self, mock_session)` (line 29)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_marketplace_stats import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/marketplace_stats.py](../superagi_models_marketplace_stats.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.646743Z
