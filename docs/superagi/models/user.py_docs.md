# superagi/models/user.py - Documentation

## File Metadata
- **Path**: `superagi/models/user.py`
- **Type**: .py
- **Size**: 1,161 bytes
- **Lines**: 39
- **Words**: ~113
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String

from superagi.models.base_model import DBBaseModel


# from pydantic import BaseModel

class User(DBBaseModel):
    """
    Model representing a user.

    Attributes:
        id (Integer): The primary key of the user.
        name (String): The name of the user.
        email (String): The email of the user.
        password (String): The password of the user.
        organisation_id (Integer): The ID of the associated organisation.
    """

    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    organisation_id = Column(Integer)
    first_login_source = Column(String)

    def __repr__(self):
        """
        Returns a string representation of the User object.

        Returns:
            str: String representation of the User object.
        """

        return f"User(id={self.id}, name='{self.name}', email='{self.email}', password='{self.password}'," \
               f"organisation_id={self.organisation_id}, first_login_source={self.first_login_source})"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **1** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String`
- `from superagi.models.base_model import DBBaseModel`
- `from pydantic import BaseModel`

### Classes

#### `User` (line 8)

Model representing a user.

    Attributes:
        id (Integer): The primary key of the user.
        name (String): The name of the user.
        email (String): The email of the user.
        passw

### Functions

#### `__repr__(self)` (line 29)

Returns a string representation of the User object.

        Returns:
            str: String representation of the User object.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.user import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.090742Z
