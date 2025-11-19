# superagi/models/api_key.py - Documentation

## File Metadata
- **Path**: `superagi/models/api_key.py`
- **Type**: .py
- **Size**: 1,312 bytes
- **Lines**: 45
- **Words**: ~100
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String, Boolean
from superagi.models.base_model import DBBaseModel
from sqlalchemy import or_

class ApiKey(DBBaseModel):
    """

    Attributes:
        

    Methods:
    """
    __tablename__ = 'api_keys'

    id = Column(Integer, primary_key=True)
    org_id = Column(Integer)
    name = Column(String)
    key = Column(String)
    is_expired= Column(Boolean)

    @classmethod
    def get_by_org_id(cls, session, org_id: int):
        db_api_keys=session.query(ApiKey).filter(ApiKey.org_id==org_id,or_(ApiKey.is_expired == False, ApiKey.is_expired == None)).all()
        return db_api_keys

    @classmethod
    def get_by_id(cls, session, id: int):
        db_api_key=session.query(ApiKey).filter(ApiKey.id==id,or_(ApiKey.is_expired == False, ApiKey.is_expired == None)).first()
        return db_api_key

    @classmethod
    def delete_by_id(cls, session,id: int):
        db_api_key = session.query(ApiKey).filter(ApiKey.id == id).first()
        db_api_key.is_expired = True
        session.commit()
        session.flush()

    @classmethod
    def update_api_key(cls, session, id: int, name: str):
        db_api_key = session.query(ApiKey).filter(ApiKey.id == id).first()
        db_api_key.name = name
        session.commit()
        session.flush()
    

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String, Boolean`
- `from superagi.models.base_model import DBBaseModel`
- `from sqlalchemy import or_`

### Classes

#### `ApiKey` (line 5)

Attributes:
        

    Methods:

### Functions

#### `get_by_org_id(cls, session, org_id: int)` (line 22)

No docstring

#### `get_by_id(cls, session, id: int)` (line 27)

No docstring

#### `delete_by_id(cls, session,id: int)` (line 32)

No docstring

#### `update_api_key(cls, session, id: int, name: str)` (line 39)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.api_key import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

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

**Generated**: 2025-11-19T02:09:30.089289Z
