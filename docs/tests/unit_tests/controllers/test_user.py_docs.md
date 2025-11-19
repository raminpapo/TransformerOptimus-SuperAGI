# tests/unit_tests/controllers/test_user.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/controllers/test_user.py`
- **Type**: .py
- **Size**: 1,400 bytes
- **Lines**: 37
- **Words**: ~152
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.user import User

client = TestClient(app)

# Define a fixture for an authenticated user
@pytest.fixture
def authenticated_user():
    # Create a mock user object with necessary attributes
    user = User()

    # Set user attributes
    user.id = 1  # User ID
    user.username = "testuser"  # User's username
    user.email = "super6@agi.com"  # User's email
    user.first_login_source = None  # User's first login source
    user.token = "mock-jwt-token"

    return user

# Test case for updating first login source when it's not set
def test_update_first_login_source(authenticated_user):
    with patch('superagi.helper.auth.db') as mock_auth_db:
        source = "github"  # Specify the source you want to set

        mock_auth_db.session.query.return_value.filter.return_value.first.return_value = authenticated_user
        response = client.post(f"users/first_login_source/{source}", headers={"Authorization": f"Bearer {authenticated_user.token}"})

        # Verify the HTTP response
        assert response.status_code == 200
        assert "first_login_source" in response.json()  # Check if the "first_login_source" field is in the response
        assert response.json()["first_login_source"] == "github"  # Check if the "source" field equals "github"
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
from superagi.models.user import User

client`

### Functions

#### `authenticated_user()` (line 13)

No docstring

#### `test_update_first_login_source(authenticated_user)` (line 27)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.controllers.test_user import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [main.py](../main.py_docs.md)
- [superagi/models/user.py](../superagi_models_user.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.849011Z
