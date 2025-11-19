# tests/unit_tests/models/test_configuration.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_configuration.py`
- **Type**: .py
- **Size**: 1,708 bytes
- **Lines**: 46
- **Words**: ~110
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from fastapi import HTTPException
from unittest.mock import MagicMock
from sqlalchemy.orm import Session
from superagi.models.configuration import Configuration
from superagi.models.agent import Agent
from superagi.models.organisation import Organisation
from superagi.models.project import Project


def test_fetch_configuration():
    mock_session = MagicMock(spec=Session)
    mock_query = mock_session.query.return_value
    mock_query.filter_by.return_value.first.return_value = Configuration(value="test_value")

    result = Configuration.fetch_configuration(mock_session, 1, "test_key")

    assert result == "test_value"
    mock_session.query.assert_called_once_with(Configuration)
    mock_query.filter_by.assert_called_once_with(organisation_id=1, key="test_key")


def test_fetch_value_by_agent_id():
    mock_session = MagicMock(spec=Session)
    mock_query = mock_session.query.return_value
    mock_query.filter.return_value.first.side_effect = [
        Agent(project_id=1), Project(organisation_id=1), Organisation(id=1), Configuration(value="test_value")
    ]

    result = Configuration.fetch_value_by_agent_id(mock_session, 1, "test_key")

    assert result == "test_value"
    assert mock_session.query.call_count == 4


def test_fetch_value_by_agent_id_agent_not_found():
    mock_session = MagicMock(spec=Session)
    mock_query = mock_session.query.return_value
    mock_query.filter.return_value.first.return_value = None

    with pytest.raises(HTTPException) as exception_info:
        Configuration.fetch_value_by_agent_id(mock_session, 1, "test_key")

    assert exception_info.value.status_code == 404
    assert exception_info.value.detail == "Agent not found"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from fastapi import HTTPException
from unittest.mock import MagicMock
from sqlalchemy.orm import Session
from superagi.models.configuration import Configuration
from superagi.models.agent import Agent
from superagi.models.organisation import Organisation
from superagi.models.project import Project


def test_fetch_configuration`

### Functions

#### `test_fetch_configuration()` (line 11)

No docstring

#### `test_fetch_value_by_agent_id()` (line 23)

No docstring

#### `test_fetch_value_by_agent_id_agent_not_found()` (line 36)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_configuration import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/project.py](../superagi_models_project.py_docs.md)
- [superagi/models/configuration.py](../superagi_models_configuration.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/organisation.py](../superagi_models_organisation.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.675229Z
