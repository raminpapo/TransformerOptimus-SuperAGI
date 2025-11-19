# tests/unit_tests/controllers/test_tool.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/controllers/test_tool.py`
- **Type**: .py
- **Size**: 2,827 bytes
- **Lines**: 85
- **Words**: ~226
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.organisation import Organisation
from superagi.models.tool import Tool
from superagi.models.toolkit import Toolkit

client = TestClient(app)


@pytest.fixture
def mocks():
    # Mock tool kit data for testing
    user_organisation = Organisation(id=1)
    toolkit_1 = Toolkit(
        id=1,
        name="toolkit_1",
        description="None",
        show_toolkit=None,
        organisation_id=1
    )
    toolkit_2 = Toolkit(
        id=1,
        name="toolkit_2",
        description="None",
        show_toolkit=None,
        organisation_id=1
    )
    user_toolkits = [toolkit_1, toolkit_2]
    tool_1 = Tool(
        id=1,
        name="tool_1",
        description="Test Tool",
        folder_name="test folder",
        file_name="test file",
        toolkit_id=1
    )
    tool_2 = Tool(
        id=1,
        name="tool_2",
        description="Test Tool",
        folder_name="test folder",
        file_name="test file",
        toolkit_id=1
    )
    tool_3 = Tool(
        id=1,
        name="tool_3",
        description="Test Tool",
        folder_name="test folder",
        file_name="test file",
        toolkit_id=2
    )
    tools = [tool_1, tool_2, tool_3]
    return user_organisation, user_toolkits, tools, toolkit_1, toolkit_2, tool_1, tool_2, tool_3


def test_get_tools_success(mocks):
    # Unpack the fixture data
    user_organisation, user_toolkits, tools, toolkit_1, toolkit_2, tool_1, tool_2, tool_3 = mocks

    # Mock the database session and query functions
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
            patch('superagi.controllers.tool.db') as mock_db, \
            patch('superagi.helper.auth.db') as mock_auth_db:

        # Mock the toolkit filtering
        mock_db.session.query.return_value.filter.return_value.all.side_effect = [user_toolkits, [tool_1, tool_2],
                                                                                  [tool_3]]

        # Call the function
        response = client.get("/tools/list")

        # Assertions
        assert response.status_code == 200
        assert response.json() == [{'id': 1, 'name': 'tool_1', 'description': 'Test Tool', 'folder_name': 'test folder',
                                    'file_name': 'test file', 'toolkit_id': 1},
                                   {'id': 1, 'name': 'tool_2', 'description': 'Test Tool', 'folder_name': 'test folder',
                                    'file_name': 'test file', 'toolkit_id': 1},
                                   {'id': 1, 'name': 'tool_3', 'description': 'Test Tool', 'folder_name': 'test folder',
                                    'file_name': 'test file', 'toolkit_id': 2}]

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch`
- `import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.organisation import Organisation
from superagi.models.tool import Tool
from superagi.models.toolkit import Toolkit

client`

### Functions

#### `mocks()` (line 15)

No docstring

#### `test_get_tools_success(mocks)` (line 61)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.controllers.test_tool import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [main.py](../main.py_docs.md)
- [superagi/models/tool.py](../superagi_models_tool.py_docs.md)
- [superagi/models/organisation.py](../superagi_models_organisation.py_docs.md)
- [superagi/models/toolkit.py](../superagi_models_toolkit.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.837238Z
