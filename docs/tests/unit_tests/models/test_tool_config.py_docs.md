# tests/unit_tests/models/test_tool_config.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_tool_config.py`
- **Type**: .py
- **Size**: 1,201 bytes
- **Lines**: 42
- **Words**: ~83
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import MagicMock, patch

import pytest

from superagi.models.tool_config import ToolConfig
from superagi.models.toolkit import Toolkit


@pytest.fixture
def mock_session():
    return MagicMock()


def test_add_or_update_existing_tool_config(mock_session):
    # Arrange
    toolkit_id = 1
    key = "example_key"
    value = "example_value"
    existing_tool_config = ToolConfig(toolkit_id=toolkit_id, key=key, value="old_value")
    mock_session.query.return_value.filter_by.return_value.first.return_value = existing_tool_config

    # Act
    ToolConfig.add_or_update(mock_session, toolkit_id, key, value)

    # Assert
    assert existing_tool_config.value == value
    mock_session.commit.assert_called_once()


def test_add_or_update_new_tool_config(mock_session):
    # Arrange
    toolkit_id = 1
    key = "example_key"
    value = "example_value"
    mock_session.query.return_value.filter_by.return_value.first.return_value = None

    # Act
    ToolConfig.add_or_update(mock_session, toolkit_id, key, value)

    # Assert
    # mock_session.add.assert_called_once_with(ToolConfig(toolkit_id=toolkit_id, key=key, value=value))
    mock_session.commit.assert_called_once()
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
- `import pytest

from superagi.models.tool_config import ToolConfig
from superagi.models.toolkit import Toolkit`

### Functions

#### `mock_session()` (line 10)

No docstring

#### `test_add_or_update_existing_tool_config(mock_session)` (line 14)

No docstring

#### `test_add_or_update_new_tool_config(mock_session)` (line 30)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_tool_config import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/toolkit.py](../superagi_models_toolkit.py_docs.md)
- [superagi/models/tool_config.py](../superagi_models_tool_config.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.631034Z
