# superagi/models/organisation.py - Documentation

## File Metadata
- **Path**: `superagi/models/organisation.py`
- **Type**: .py
- **Size**: 2,134 bytes
- **Lines**: 69
- **Words**: ~171
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String

from superagi.helper.tool_helper import register_toolkits
from superagi.models.base_model import DBBaseModel


class Organisation(DBBaseModel):
    """
    Model representing an organization.

    Attributes:
        id (Integer): The primary key of the organization.
        name (String): The name of the organization.
        description (String): The description of the organization.
    """

    __tablename__ = 'organisations'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)

    def __repr__(self):
        """
        Returns a string representation of the Organisation object.

        Returns:
            str: String representation of the Organisation object.
        """

        return f"Organisation(id={self.id}, name='{self.name}')"

    @classmethod
    def find_or_create_organisation(cls, session, user):
        """
        Finds or creates an organization for the given user.

        Args:
            session: The database session.
            user: The user object.

        Returns:
            Organisation: The found or created organization.
        """

        if user.organisation_id is not None:
            organisation = session.query(Organisation).filter(Organisation.id == user.organisation_id).first()
            return organisation

        existing_organisation = session.query(Organisation).filter(
            Organisation.name == "Default Organization - " + str(user.id)).first()

        if existing_organisation is not None:
            user.organisation_id = existing_organisation.id
            session.commit()
            return existing_organisation
        new_organisation = Organisation(
            name="Default Organization - " + str(user.id),
            description="New default organiztaion",
        )

        session.add(new_organisation)
        session.commit()
        session.flush()
        user.organisation_id = new_organisation.id
        session.commit()
        register_toolkits(session=session, organisation=new_organisation)
        return new_organisation

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String`
- `from superagi.helper.tool_helper import register_toolkits`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `Organisation` (line 7)

Model representing an organization.

    Attributes:
        id (Integer): The primary key of the organization.
        name (String): The name of the organization.
        description (String): The d

### Functions

#### `__repr__(self)` (line 23)

Returns a string representation of the Organisation object.

        Returns:
            str: String representation of the Organisation object.

#### `find_or_create_organisation(cls, session, user)` (line 34)

Finds or creates an organization for the given user.

        Args:
            session: The database session.
            user: The user object.

        Returns:
            Organisation: The found 

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.organisation import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/tool_helper.py](../superagi_helper_tool_helper.py_docs.md)
- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.019571Z
