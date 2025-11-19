# superagi/models/vector_db_indices.py - Documentation

## File Metadata
- **Path**: `superagi/models/vector_db_indices.py`
- **Type**: .py
- **Size**: 2,335 bytes
- **Lines**: 59
- **Words**: ~184
- **Last Modified**: See git history

---

## Original Source Code

```python
from __future__ import annotations

from sqlalchemy import Column, Integer, String

# from superagi.models import AgentConfiguration
from superagi.models.base_model import DBBaseModel


class VectordbIndices(DBBaseModel):
    """
    Represents an vector db index.
    Attributes:
        id (int): The unique identifier of the index/collection also referred to as class in Weaviate.
        name (str): The name of the index/collection.
        vector_db_id (int): The identifier of the associated vector db.
    """

    __tablename__ = 'vector_db_indices'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    vector_db_id = Column(Integer)
    dimensions = Column(Integer)
    state = Column(String)

    def __repr__(self):
        """
        Returns a string representation of the Vector db index object.
        Returns:
            str: String representation of the Vector db index.
        """
        return f"VectordbIndices(id={self.id}, name='{self.name}', vector_db_id={self.vector_db_id}, dimensions={self.dimensions}, state={self.state})"

    @classmethod
    def get_vector_index_from_id(cls, session, vector_db_index_id):
        vector_db_index = session.query(VectordbIndices).filter(VectordbIndices.id == vector_db_index_id).first()
        return vector_db_index

    @classmethod
    def get_vector_indices_from_vectordb(cls, session, vector_db_id):
        vector_indices = session.query(VectordbIndices).filter(VectordbIndices.vector_db_id == vector_db_id).all()
        return vector_indices

    @classmethod
    def delete_vector_db_index(cls, session, vector_index_id):
        session.query(VectordbIndices).filter(VectordbIndices.id == vector_index_id).delete()
        session.commit()

    @classmethod
    def add_vector_index(cls, session, index_name, vector_db_id, state, dimensions = None): #will be none only in the case of weaviate
        vector_index = VectordbIndices(name=index_name, vector_db_id=vector_db_id, dimensions=dimensions, state=state)
        session.add(vector_index)
        session.commit()

    @classmethod
    def update_vector_index_state(cls, session, index_id, state):
        vector_index = session.query(VectordbIndices).filter(VectordbIndices.id == index_id).first()
        vector_index.state = state
        session.commit()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from __future__ import annotations`
- `from sqlalchemy import Column, Integer, String`
- `from superagi.models import AgentConfiguration`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `VectordbIndices` (line 9)

Represents an vector db index.
    Attributes:
        id (int): The unique identifier of the index/collection also referred to as class in Weaviate.
        name (str): The name of the index/collecti

### Functions

#### `__repr__(self)` (line 26)

Returns a string representation of the Vector db index object.
        Returns:
            str: String representation of the Vector db index.

#### `get_vector_index_from_id(cls, session, vector_db_index_id)` (line 35)

No docstring

#### `get_vector_indices_from_vectordb(cls, session, vector_db_id)` (line 40)

No docstring

#### `delete_vector_db_index(cls, session, vector_index_id)` (line 45)

No docstring

#### `add_vector_index(cls, session, index_name, vector_db_id, state, dimensions = None)` (line 50)

No docstring

#### `update_vector_index_state(cls, session, index_id, state)` (line 56)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.vector_db_indices import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.037131Z
