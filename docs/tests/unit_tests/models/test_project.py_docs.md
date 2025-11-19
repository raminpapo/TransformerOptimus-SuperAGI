# tests/unit_tests/models/test_project.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_project.py`
- **Type**: .py
- **Size**: 1,467 bytes
- **Lines**: 42
- **Words**: ~170
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import create_autospec

from sqlalchemy.orm import Session
from superagi.models.project import Project

def test_find_by_org_id():
    # Create a mock session
    session = create_autospec(Session)

    # Create a sample org ID
    org_id = 123

    # Create a mock project object to be returned by the session query
    mock_project = Project(id=1, name="Test Project", organisation_id=org_id, description="Project for testing")

    # Configure the session query to return the mock project
    session.query.return_value.filter.return_value.first.return_value = mock_project

    # Call the method under test
    project = Project.find_by_org_id(session, org_id)

    # Assert that the returned project object matches the mock project
    assert project == mock_project

def test_find_by_id():
    # Create a mock session
    session = create_autospec(Session)

    # Create a sample project ID
    project_id = 123

    # Create a mock project object to be returned by the session query
    mock_project = Project(id=project_id, name="Test Project", organisation_id=1, description="Project for testing")

    # Configure the session query to return the mock project
    session.query.return_value.filter.return_value.first.return_value = mock_project

    # Call the method under test
    project = Project.find_by_id(session, project_id)

    # Assert that the returned project object matches the mock project
    assert project == mock_project
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import create_autospec`
- `from sqlalchemy.orm import Session`
- `from superagi.models.project import Project`

### Functions

#### `test_find_by_org_id()` (line 6)

No docstring

#### `test_find_by_id()` (line 25)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_project import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/project.py](../superagi_models_project.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.641351Z
