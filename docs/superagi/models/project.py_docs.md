# superagi/models/project.py - Documentation

## File Metadata
- **Path**: `superagi/models/project.py`
- **Type**: .py
- **Size**: 2,192 bytes
- **Lines**: 67
- **Words**: ~187
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String,ForeignKey
from superagi.models.base_model import DBBaseModel


class Project(DBBaseModel):
    """
    Model representing a project.

    Attributes:
        id (Integer): The primary key of the project.
        name (String): The name of the project.
        organisation_id (Integer): The ID of the organization to which the project belongs.
        description (String): The description of the project.
    """

    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    organisation_id = Column(Integer)
    description = Column(String)

    def __repr__(self):
        """
        Returns a string representation of the Project object.

        Returns:
            str: String representation of the Project object.
        """

        return f"Project(id={self.id}, name='{self.name}')"

    @classmethod
    def find_or_create_default_project(cls, session, organisation_id):
        """
            Finds or creates the default project for the given organization.

            Args:
                session: The database session.
                organisation_id (int): The ID of the organization.

            Returns:
                Project: The found or created default project.
        """
        project = session.query(Project).filter(Project.organisation_id == organisation_id, Project.name == "Default Project").first()
        if project is None:
            default_project = Project(
                name="Default Project",
                organisation_id=organisation_id,
                description="New Default Project"
            )
            session.add(default_project)
            session.commit()
            session.flush()
        else:
            default_project = project
        return default_project

    @classmethod
    def find_by_org_id(cls, session, org_id: int):
        project = session.query(Project).filter(Project.organisation_id == org_id).first()
        return project
    
    @classmethod
    def find_by_id(cls, session, project_id: int):
        project = session.query(Project).filter(Project.id == project_id).first()
        return project
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String,ForeignKey`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `Project` (line 5)

Model representing a project.

    Attributes:
        id (Integer): The primary key of the project.
        name (String): The name of the project.
        organisation_id (Integer): The ID of the or

### Functions

#### `__repr__(self)` (line 23)

Returns a string representation of the Project object.

        Returns:
            str: String representation of the Project object.

#### `find_or_create_default_project(cls, session, organisation_id)` (line 34)

Finds or creates the default project for the given organization.

            Args:
                session: The database session.
                organisation_id (int): The ID of the organization.

 

#### `find_by_org_id(cls, session, org_id: int)` (line 60)

No docstring

#### `find_by_id(cls, session, project_id: int)` (line 65)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.project import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.045524Z
