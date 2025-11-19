# superagi/controllers/api_key.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/api_key.py`
- **Type**: .py
- **Size**: 2,018 bytes
- **Lines**: 69
- **Words**: ~168
- **Last Modified**: See git history

---

## Original Source Code

```python
import json
import uuid
from fastapi import APIRouter, Body
from fastapi import HTTPException, Depends
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db
from pydantic import BaseModel
from superagi.helper.auth import get_user_organisation, validate_api_key
from superagi.helper.auth import check_auth
from superagi.models.api_key import ApiKey
from typing import Optional, Annotated

router = APIRouter()


class ApiKeyIn(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True


class ApiKeyDeleteIn(BaseModel):
    id: int

    class Config:
        orm_mode = True


@router.post("")
def create_api_key(name: Annotated[str, Body(embed=True)], Authorize: AuthJWT = Depends(check_auth),
                   organisation=Depends(get_user_organisation)):
    api_key = str(uuid.uuid4())
    obj = ApiKey(key=api_key, name=name, org_id=organisation.id)
    db.session.add(obj)
    db.session.commit()
    db.session.flush()
    return {"api_key": api_key}


@router.get("/validate")
def validate_api_key(api_key: str = Depends(validate_api_key)):
    return {"success": True}


@router.get("")
def get_all(Authorize: AuthJWT = Depends(check_auth), organisation=Depends(get_user_organisation)):
    api_keys = ApiKey.get_by_org_id(db.session, organisation.id)
    return api_keys


@router.delete("/{api_key_id}")
def delete_api_key(api_key_id: int, Authorize: AuthJWT = Depends(check_auth)):
    api_key = ApiKey.get_by_id(db.session, api_key_id)
    if api_key is None:
        raise HTTPException(status_code=404, detail="API key not found")
    ApiKey.delete_by_id(db.session, api_key_id)
    return {"success": True}


@router.put("")
def edit_api_key(api_key_in: ApiKeyIn, Authorize: AuthJWT = Depends(check_auth)):
    api_key = ApiKey.get_by_id(db.session, api_key_in.id)
    if api_key is None:
        raise HTTPException(status_code=404, detail="API key not found")
    ApiKey.update_api_key(db.session, api_key_in.id, api_key_in.name)
    return {"success": True}

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **4** class(es)
- **5** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json
import uuid
from fastapi import APIRouter, Body
from fastapi import HTTPException, Depends
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db
from pydantic import BaseModel
from superagi.helper.auth import get_user_organisation, validate_api_key
from superagi.helper.auth import check_auth
from superagi.models.api_key import ApiKey
from typing import Optional, Annotated

router`

### Classes

#### `ApiKeyIn` (line 16)

No docstring

#### `Config` (line 20)

No docstring

#### `ApiKeyDeleteIn` (line 24)

No docstring

#### `Config` (line 27)

No docstring

### Functions

#### `create_api_key(name: Annotated[str, Body(embed=True)` (line 32)

No docstring

#### `validate_api_key(api_key: str = Depends(validate_api_key)` (line 43)

No docstring

#### `get_all(Authorize: AuthJWT = Depends(check_auth)` (line 48)

No docstring

#### `delete_api_key(api_key_id: int, Authorize: AuthJWT = Depends(check_auth)` (line 54)

No docstring

#### `edit_api_key(api_key_in: ApiKeyIn, Authorize: AuthJWT = Depends(check_auth)` (line 63)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.api_key import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/models/api_key.py](../superagi_models_api_key.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.579081Z
