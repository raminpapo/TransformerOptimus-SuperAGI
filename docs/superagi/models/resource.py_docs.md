# superagi/models/resource.py - Documentation

## File Metadata
- **Path**: `superagi/models/resource.py`
- **Type**: .py
- **Size**: 2,484 bytes
- **Lines**: 69
- **Words**: ~240
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String, Float, Text
from superagi.models.base_model import DBBaseModel
from sqlalchemy.orm import sessionmaker


class Resource(DBBaseModel):
    """
    Model representing a resource.

    Attributes:
        id (Integer): The primary key of the resource.
        name (String): The name of the resource.
        storage_type (String): The storage type of the resource (FILESERVER, S3).
        path (String): The path of the resource (required for S3 storage type).
        size (Integer): The size of the resource.
        type (String): The type of the resource (e.g., application/pdf).
        channel (String): The channel of the resource (INPUT, OUTPUT).
        agent_id (Integer): The ID of the agent associated with the resource.
        agent_execution_id (Integer) : The ID of the agent execution corresponding to resource
    """

    __tablename__ = 'resources'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    storage_type = Column(String)  # FILESERVER,S3
    path = Column(String)  # need for S3
    size = Column(Integer)
    type = Column(String)  # application/pdf etc
    channel = Column(String)  # INPUT,OUTPUT
    agent_id = Column(Integer)
    agent_execution_id = Column(Integer)
    summary = Column(Text)

    def __repr__(self):
        """
        Returns a string representation of the Resource object.

        Returns:
            str: String representation of the Resource object.
        """

        return f"Resource(id={self.id}, name='{self.name}', storage_type='{self.storage_type}', path='{self.path}, size='{self.size}', type='{self.type}', channel={self.channel}, agent_id={self.agent_id}, agent_execution_id={self.agent_execution_id})"

    @staticmethod
    def validate_resource_type(storage_type):
        """
        Validates the resource type.

        Args:
            storage_type (str): The storage type to validate.

        Raises:
            InvalidResourceType: If the storage type is invalid.
        """

        valid_types = ["FILE", "S3"]

        if storage_type not in valid_types:
            raise InvalidResourceType("Invalid resource type")
    
    @classmethod
    def find_by_run_ids(cls, session, run_ids: list):
        db_resources_arr=session.query(Resource).filter(Resource.agent_execution_id.in_(run_ids)).all()
        return db_resources_arr
    
class InvalidResourceType(Exception):
    """Custom exception for invalid resource type"""

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **3** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String, Float, Text`
- `from superagi.models.base_model import DBBaseModel`
- `from sqlalchemy.orm import sessionmaker`

### Classes

#### `Resource` (line 6)

Model representing a resource.

    Attributes:
        id (Integer): The primary key of the resource.
        name (String): The name of the resource.
        storage_type (String): The storage type 

#### `InvalidResourceType` (line 67)

Custom exception for invalid resource type

### Functions

#### `__repr__(self)` (line 35)

Returns a string representation of the Resource object.

        Returns:
            str: String representation of the Resource object.

#### `validate_resource_type(storage_type)` (line 46)

Validates the resource type.

        Args:
            storage_type (str): The storage type to validate.

        Raises:
            InvalidResourceType: If the storage type is invalid.

#### `find_by_run_ids(cls, session, run_ids: list)` (line 63)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.resource import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.051974Z
