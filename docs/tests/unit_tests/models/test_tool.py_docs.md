# tests/unit_tests/models/test_tool.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_tool.py`
- **Type**: .py
- **Size**: 1,141 bytes
- **Lines**: 34
- **Words**: ~118
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import MagicMock, call
from sqlalchemy.orm.exc import NoResultFound
from superagi.models.tool import Tool
from superagi.controllers.types.agent_with_config import AgentConfigInput
from fastapi import HTTPException
from typing import List

@pytest.fixture
def mock_session():
    session = MagicMock()
    get_mock = MagicMock()
    get_mock.side_effect = [MagicMock(), NoResultFound()]   # assuming 2nd tool won't be found
    session.query.return_value.get = get_mock
    return session


def test_get_invalid_tools(mock_session):
    # Set up the mock session such that the second tool is not found
    mock_session.query.return_value.get.side_effect = [MagicMock(), None]

    # Call the get_invalid_tools method with tool_ids as [1, 2]
    invalid_tool_ids = Tool.get_invalid_tools([1, 2], mock_session)

    # Assert that the returned invalid tool IDs is as expected
    assert invalid_tool_ids == [2]

    # Assert that mock_session.query().get() was called with the correct arguments
    calls = [call(Tool).get(1), call(Tool).get(2)]
    mock_session.query.assert_has_calls(calls, any_order=True)




```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import MagicMock, call
from sqlalchemy.orm.exc import NoResultFound
from superagi.models.tool import Tool
from superagi.controllers.types.agent_with_config import AgentConfigInput
from fastapi import HTTPException
from typing import List`

### Functions

#### `mock_session()` (line 10)

No docstring

#### `test_get_invalid_tools(mock_session)` (line 18)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_tool import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/controllers/types/agent_with_config.py](../superagi_controllers_types_agent_with_config.py_docs.md)
- [superagi/models/tool.py](../superagi_models_tool.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.632510Z
