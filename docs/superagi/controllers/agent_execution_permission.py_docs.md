# superagi/controllers/agent_execution_permission.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/agent_execution_permission.py`
- **Type**: .py
- **Size**: 6,414 bytes
- **Lines**: 159
- **Words**: ~518
- **Last Modified**: See git history

---

## Original Source Code

```python
from datetime import datetime
from typing import Annotated

from fastapi_sqlalchemy import db
from fastapi import HTTPException, Depends, Body
from fastapi_jwt_auth import AuthJWT
from pydantic import BaseModel

from superagi.models.agent_execution import AgentExecution
from superagi.models.agent_execution_permission import AgentExecutionPermission
from superagi.worker import execute_agent
from fastapi import APIRouter

from superagi.helper.auth import check_auth
# from superagi.types.db import AgentExecutionPermissionOut, AgentExecutionPermissionIn

router = APIRouter()


class AgentExecutionPermissionOut(BaseModel):
    id: int
    agent_execution_id: int
    agent_id: int
    status: str
    tool_name: str
    user_feedback: str
    assistant_reply: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class AgentExecutionPermissionIn(BaseModel):
    agent_execution_id: int
    agent_id: int
    status: str
    tool_name: str
    user_feedback: str
    assistant_reply: str

    class Config:
        orm_mode = True


@router.get("/get/{agent_execution_permission_id}")
def get_agent_execution_permission(agent_execution_permission_id: int,
                                   Authorize: AuthJWT = Depends(check_auth)):
    """
    Get an agent execution permission by its ID.

    Args:
        agent_execution_permission_id (int): The ID of the agent execution permission.
        Authorize (AuthJWT, optional): Authentication object. Defaults to Depends(check_auth).

    Raises:
        HTTPException: If the agent execution permission is not found.

    Returns:
        AgentExecutionPermission: The requested agent execution permission.
    """

    db_agent_execution_permission = db.session.query(AgentExecutionPermission).get(agent_execution_permission_id)
    if not db_agent_execution_permission:
        raise HTTPException(status_code=404, detail="Agent execution permission not found")
    return db_agent_execution_permission


@router.post("/add", response_model=AgentExecutionPermissionOut)
def create_agent_execution_permission(
        agent_execution_permission: AgentExecutionPermissionIn
        , Authorize: AuthJWT = Depends(check_auth)):
    """
    Create a new agent execution permission.

    Args:
        agent_execution_permission : An instance of AgentExecutionPermission model as json.
        Authorize (AuthJWT, optional): Authorization token, by default depends on the check_auth function.

    Returns:
        new_agent_execution_permission: A newly created agent execution permission instance.
    """
    new_agent_execution_permission = AgentExecutionPermission(**agent_execution_permission.dict())
    db.session.add(new_agent_execution_permission)
    db.session.commit()
    return new_agent_execution_permission


@router.patch("/update/{agent_execution_permission_id}",
              response_model=AgentExecutionPermissionIn)
def update_agent_execution_permission(agent_execution_permission_id: int,
                                      agent_execution_permission: AgentExecutionPermissionIn,
                                      Authorize: AuthJWT = Depends(check_auth)):
    """
    Update an AgentExecutionPermission in the database.

    Given an agent_execution_permission_id and the updated agent_execution_permission, this function updates the
    corresponding AgentExecutionPermission in the database. If the AgentExecutionPermission is not found, an HTTPException
    is raised.

    Args:
        agent_execution_permission_id (int): The ID of the AgentExecutionPermission to update.
        agent_execution_permission : The updated AgentExecutionPermission object as json.
        Authorize (AuthJWT, optional): Dependency to authenticate the user.

    Returns:
        db_agent_execution_permission (AgentExecutionPermission): The updated AgentExecutionPermission in the database.

    Raises:
        HTTPException: If the AgentExecutionPermission is not found in the database.
    """
    db_agent_execution_permission = db.session.query(AgentExecutionPermission).get(agent_execution_permission_id)
    if not db_agent_execution_permission:
        raise HTTPException(status_code=404, detail="Agent execution permission not found")

    for key, value in agent_execution_permission.dict().items():
        setattr(db_agent_execution_permission, key, value)

    db.session.commit()
    return db_agent_execution_permission


@router.put("/update/status/{agent_execution_permission_id}")
def update_agent_execution_permission_status(agent_execution_permission_id: int,
                                             status: Annotated[bool, Body(embed=True)],
                                             user_feedback: Annotated[str, Body(embed=True)] = "",
                                             Authorize: AuthJWT = Depends(check_auth)):
    """
    Update the execution permission status of an agent in the database.

    This function updates the execution permission status of an agent in the database. The status can be
    either "APPROVED" or "REJECTED". The function also updates the user feedback if provided,
    commits the changes to the database, and enqueues the agent for execution.

    :params:
    - agent_execution_permission_id (int): The ID of the agent execution permission
    - status (bool): The status of the agent execution permission, True for "APPROVED", False for "REJECTED"
    - user_feedback (str): Optional user feedback on the status update
    - Authorize (AuthJWT): Dependency function to check user authorization

    :return:
    - A dictionary containing a "success" key with the value True to indicate a successful update.
    """

    agent_execution_permission = db.session.query(AgentExecutionPermission).get(agent_execution_permission_id)
    print(agent_execution_permission)
    if agent_execution_permission is None:
        raise HTTPException(status_code=400, detail="Invalid Request")
    if status is None:
        raise HTTPException(status_code=400, detail="Invalid Request status is required")
    agent_execution_permission.status = "APPROVED" if status else "REJECTED"
    agent_execution_permission.user_feedback = user_feedback.strip() if len(user_feedback.strip()) > 0 else None
    db.session.commit()

    execute_agent.delay(agent_execution_permission.agent_execution_id, datetime.now())

    return {"success": True}

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **4** class(es)
- **4** function(s)
- **12** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from datetime import datetime`
- `from typing import Annotated`
- `from fastapi_sqlalchemy import db`
- `from fastapi import HTTPException, Depends, Body`
- `from fastapi_jwt_auth import AuthJWT`
- `from pydantic import BaseModel`
- `from superagi.models.agent_execution import AgentExecution`
- `from superagi.models.agent_execution_permission import AgentExecutionPermission`
- `from superagi.worker import execute_agent`
- `from fastapi import APIRouter`
- `from superagi.helper.auth import check_auth`
- `from superagi.types.db import AgentExecutionPermissionOut, AgentExecutionPermissionIn`

### Classes

#### `AgentExecutionPermissionOut` (line 20)

No docstring

#### `Config` (line 31)

No docstring

#### `AgentExecutionPermissionIn` (line 35)

No docstring

#### `Config` (line 43)

No docstring

### Functions

#### `get_agent_execution_permission(agent_execution_permission_id: int,
                                   Authorize: AuthJWT = Depends(check_auth)` (line 48)

Get an agent execution permission by its ID.

    Args:
        agent_execution_permission_id (int): The ID of the agent execution permission.
        Authorize (AuthJWT, optional): Authentication obj

#### `create_agent_execution_permission(agent_execution_permission: AgentExecutionPermissionIn
        , Authorize: AuthJWT = Depends(check_auth)` (line 71)

Create a new agent execution permission.

    Args:
        agent_execution_permission : An instance of AgentExecutionPermission model as json.
        Authorize (AuthJWT, optional): Authorization tok

#### `update_agent_execution_permission(agent_execution_permission_id: int,
                                      agent_execution_permission: AgentExecutionPermissionIn,
                                      Authorize: AuthJWT = Depends(check_auth)` (line 92)

Update an AgentExecutionPermission in the database.

    Given an agent_execution_permission_id and the updated agent_execution_permission, this function updates the
    corresponding AgentExecutionPe

#### `update_agent_execution_permission_status(agent_execution_permission_id: int,
                                             status: Annotated[bool, Body(embed=True)` (line 125)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.agent_execution_permission import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/worker.py](../superagi_worker.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/agent_execution_permission.py](../superagi_models_agent_execution_permission.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.483379Z
