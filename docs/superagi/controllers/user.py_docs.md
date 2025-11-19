# superagi/controllers/user.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/user.py`
- **Type**: .py
- **Size**: 3,884 bytes
- **Lines**: 151
- **Words**: ~352
- **Last Modified**: See git history

---

## Original Source Code

```python
from datetime import datetime
from typing import Optional

from fastapi_sqlalchemy import db
from fastapi import HTTPException, Depends, Request
from fastapi_jwt_auth import AuthJWT
from pydantic import BaseModel

from superagi.models.organisation import Organisation
from superagi.models.project import Project
from superagi.models.user import User
from fastapi import APIRouter

from superagi.helper.auth import check_auth, get_current_user
from superagi.lib.logger import logger

from superagi.models.models_config import ModelsConfig

# from superagi.types.db import UserBase, UserIn, UserOut

router = APIRouter()


class UserBase(BaseModel):
    name: str
    email: str
    password: str

    class Config:
        orm_mode = True


class UserOut(UserBase):
    id: int
    organisation_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class UserIn(UserBase):
    organisation_id: Optional[int]

    class Config:
        orm_mode = True


# CRUD Operations
@router.post("/add", response_model=UserOut, status_code=201)
def create_user(user: UserIn,
                Authorize: AuthJWT = Depends(check_auth)):
    """
    Create a new user.

    Args:
        user (UserIn): User data.

    Returns:
        User: The created user.

    Raises:
        HTTPException (status_code=400): If there is an issue creating the user.

    """

    db_user = db.session.query(User).filter(User.email == user.email).first()
    if db_user:
        return db_user
    db_user = User(name=user.name, email=user.email, password=user.password, organisation_id=user.organisation_id)
    db.session.add(db_user)
    db.session.commit()
    db.session.flush()
    organisation = Organisation.find_or_create_organisation(db.session, db_user)
    Project.find_or_create_default_project(db.session, organisation.id)
    logger.info("User created", db_user)

    #adding local llm configuration
    ModelsConfig.add_llm_config(db.session, organisation.id)
    
    return db_user


@router.get("/get/{user_id}", response_model=UserOut)
def get_user(user_id: int,
             Authorize: AuthJWT = Depends(check_auth)):
    """
    Get a particular user details.

    Args:
        user_id (int): ID of the user.

    Returns:
        User: The user details.

    Raises:
        HTTPException (status_code=404): If the user with the specified ID is not found.

    """

    # Authorize.jwt_required()
    db_user = db.session.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.put("/update/{user_id}", response_model=UserOut)
def update_user(user_id: int,
                user: UserBase,
                Authorize: AuthJWT = Depends(check_auth)):
    """
    Update a particular user.

    Args:
        user_id (int): ID of the user.
        user (UserIn): Updated user data.

    Returns:
        User: The updated user details.

    Raises:
        HTTPException (status_code=404): If the user with the specified ID is not found.

    """

    db_user = db.session.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    db_user.name = user.name
    db_user.email = user.email
    db_user.password = user.password

    db.session.commit()
    return db_user


@router.post("/first_login_source/{source}")
def update_first_login_source(source: str, Authorize: AuthJWT = Depends(check_auth)):
    """ Update first login source of the user """
    user = get_current_user(Authorize)
    # valid_sources = ['google', 'github', 'email']
    if user.first_login_source is None or user.first_login_source == '':
        user.first_login_source = source
    db.session.commit()
    db.session.flush()
    logger.info("User : ",user)
    return user

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **6** class(es)
- **4** function(s)
- **14** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from datetime import datetime`
- `from typing import Optional`
- `from fastapi_sqlalchemy import db`
- `from fastapi import HTTPException, Depends, Request`
- `from fastapi_jwt_auth import AuthJWT`
- `from pydantic import BaseModel`
- `from superagi.models.organisation import Organisation`
- `from superagi.models.project import Project`
- `from superagi.models.user import User`
- `from fastapi import APIRouter`
- `from superagi.helper.auth import check_auth, get_current_user`
- `from superagi.lib.logger import logger`
- `from superagi.models.models_config import ModelsConfig`
- `from superagi.types.db import UserBase, UserIn, UserOut`

### Classes

#### `UserBase` (line 24)

No docstring

#### `Config` (line 29)

No docstring

#### `UserOut` (line 33)

No docstring

#### `Config` (line 39)

No docstring

#### `UserIn` (line 43)

No docstring

#### `Config` (line 46)

No docstring

### Functions

#### `create_user(user: UserIn,
                Authorize: AuthJWT = Depends(check_auth)` (line 52)

Create a new user.

    Args:
        user (UserIn): User data.

    Returns:
        User: The created user.

    Raises:
        HTTPException (status_code=400): If there is an issue creating the us

#### `get_user(user_id: int,
             Authorize: AuthJWT = Depends(check_auth)` (line 86)

Get a particular user details.

    Args:
        user_id (int): ID of the user.

    Returns:
        User: The user details.

    Raises:
        HTTPException (status_code=404): If the user with th

#### `update_user(user_id: int,
                user: UserBase,
                Authorize: AuthJWT = Depends(check_auth)` (line 110)

Update a particular user.

    Args:
        user_id (int): ID of the user.
        user (UserIn): Updated user data.

    Returns:
        User: The updated user details.

    Raises:
        HTTPExc

#### `update_first_login_source(source: str, Authorize: AuthJWT = Depends(check_auth)` (line 141)

Update first login source of the user

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.user import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/models/project.py](../superagi_models_project.py_docs.md)
- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/models/user.py](../superagi_models_user.py_docs.md)
- [superagi/models/models_config.py](../superagi_models_models_config.py_docs.md)
- [superagi/models/organisation.py](../superagi_models_organisation.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.582020Z
