# superagi/models/vector_dbs.py - Documentation

## File Metadata
- **Path**: `superagi/models/vector_dbs.py`
- **Type**: .py
- **Size**: 2,360 bytes
- **Lines**: 68
- **Words**: ~186
- **Last Modified**: See git history

---

## Original Source Code

```python
from __future__ import annotations
import requests

from sqlalchemy import Column, Integer, String

# from superagi.models import AgentConfiguration
from superagi.models.base_model import DBBaseModel

marketplace_url = "https://app.superagi.com/api"
# marketplace_url = "http://localhost:8001"

class Vectordbs(DBBaseModel):
    """
    Represents an vector db entity.
    Attributes:
        id (int): The unique identifier of the agent.
        name (str): The name of the database.
        db_type (str): The name of the db agent.
        organisation_id (int): The identifier of the associated organisation.
    """

    __tablename__ = 'vector_dbs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    db_type = Column(String)
    organisation_id = Column(Integer)

    def __repr__(self):
        """
        Returns a string representation of the Vector db object.
        Returns:
            str: String representation of the Vector db.
        """
        return f"Vector(id={self.id}, name='{self.name}', db_type='{self.db_type}' organisation_id={self.organisation_id}, updated_at={self.updated_at})"

    @classmethod
    def get_vector_db_from_id(cls, session, vector_db_id):
        vector_db = session.query(Vectordbs).filter(Vectordbs.id == vector_db_id).first()
        return vector_db

    @classmethod
    def fetch_marketplace_list(cls):
        headers = {'Content-Type': 'application/json'}
        response = requests.get(
            marketplace_url + f"/vector_dbs/marketplace/list",
            headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return []

    @classmethod
    def get_vector_db_from_organisation(cls, session, organisation):
        vector_db_list = session.query(Vectordbs).filter(Vectordbs.organisation_id == organisation.id).all()
        return vector_db_list

    @classmethod
    def add_vector_db(cls, session, name, db_type, organisation):
        vector_db = Vectordbs(name=name, db_type=db_type, organisation_id=organisation.id)
        session.add(vector_db)
        session.commit()
        return vector_db

    @classmethod
    def delete_vector_db(cls, session, vector_db_id):
        session.query(Vectordbs).filter(Vectordbs.id == vector_db_id).delete()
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
- `import requests

from sqlalchemy import Column, Integer, String`
- `from superagi.models import AgentConfiguration`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `Vectordbs` (line 12)

Represents an vector db entity.
    Attributes:
        id (int): The unique identifier of the agent.
        name (str): The name of the database.
        db_type (str): The name of the db agent.
   

### Functions

#### `__repr__(self)` (line 29)

Returns a string representation of the Vector db object.
        Returns:
            str: String representation of the Vector db.

#### `get_vector_db_from_id(cls, session, vector_db_id)` (line 38)

No docstring

#### `fetch_marketplace_list(cls)` (line 43)

No docstring

#### `get_vector_db_from_organisation(cls, session, organisation)` (line 54)

No docstring

#### `add_vector_db(cls, session, name, db_type, organisation)` (line 59)

No docstring

#### `delete_vector_db(cls, session, vector_db_id)` (line 66)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.vector_dbs import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.065636Z
