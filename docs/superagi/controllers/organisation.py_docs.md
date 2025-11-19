# superagi/controllers/organisation.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/organisation.py`
- **Type**: .py
- **Size**: 5,965 bytes
- **Lines**: 195
- **Words**: ~460
- **Last Modified**: See git history

---

## Original Source Code

```python
from datetime import datetime

from fastapi import APIRouter
from fastapi import HTTPException, Depends
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db
from pydantic import BaseModel

from superagi.helper.auth import get_user_organisation
from superagi.helper.auth import check_auth
from superagi.helper.encyption_helper import decrypt_data
from superagi.helper.tool_helper import register_toolkits
from superagi.llms.google_palm import GooglePalm
from superagi.llms.llm_model_factory import build_model_with_api_key
from superagi.llms.openai import OpenAi
from superagi.models.configuration import Configuration
from superagi.models.organisation import Organisation
from superagi.models.project import Project
from superagi.models.user import User
from superagi.lib.logger import logger
from superagi.models.workflows.agent_workflow import AgentWorkflow

# from superagi.types.db import OrganisationIn, OrganisationOut

router = APIRouter()


class OrganisationOut(BaseModel):
    id: int
    name: str
    description: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class OrganisationIn(BaseModel):
    name: str
    description: str

    class Config:
        orm_mode = True


# CRUD Operations
@router.post("/add", response_model=OrganisationOut, status_code=201)
def create_organisation(organisation: OrganisationIn,
                        Authorize: AuthJWT = Depends(check_auth)):
    """
    Create a new organisation.

    Args:
        organisation: Organisation data.

    Returns:
        dict: Dictionary containing the created organisation.

    Raises:
        HTTPException (status_code=400): If there is an issue creating the organisation.

    """

    new_organisation = Organisation(
        name=organisation.name,
        description=organisation.description,
    )
    db.session.add(new_organisation)
    db.session.commit()
    db.session.flush()
    register_toolkits(session=db.session, organisation=new_organisation)
    logger.info(new_organisation)

    return new_organisation


@router.get("/get/{organisation_id}", response_model=OrganisationOut)
def get_organisation(organisation_id: int, Authorize: AuthJWT = Depends(check_auth)):
    """
    Get organisation details by organisation_id.

    Args:
        organisation_id: ID of the organisation.

    Returns:
        dict: Dictionary containing the organisation details.

    Raises:
        HTTPException (status_code=404): If the organisation with the specified ID is not found.

    """

    db_organisation = db.session.query(Organisation).filter(Organisation.id == organisation_id).first()
    if not db_organisation:
        raise HTTPException(status_code=404, detail="organisation not found")
    return db_organisation


@router.put("/update/{organisation_id}", response_model=OrganisationOut)
def update_organisation(organisation_id: int, organisation: OrganisationIn,
                        Authorize: AuthJWT = Depends(check_auth)):
    """
    Update organisation details by organisation_id.

    Args:
        organisation_id: ID of the organisation.
        organisation: Updated organisation data.

    Returns:
        dict: Dictionary containing the updated organisation details.

    Raises:
        HTTPException (status_code=404): If the organisation with the specified ID is not found.

    """

    db_organisation = db.session.query(Organisation).filter(Organisation.id == organisation_id).first()
    if not db_organisation:
        raise HTTPException(status_code=404, detail="Organisation not found")

    db_organisation.name = organisation.name
    db_organisation.description = organisation.description
    db.session.commit()

    return db_organisation


@router.get("/get/user/{user_id}", response_model=OrganisationOut, status_code=201)
def get_organisations_by_user(user_id: int):
    """
    Get organisations associated with a user.If Organisation does not exists a new organisation is created

    Args:
        user_id: ID of the user.

    Returns:
        dict: Dictionary containing the organisation details.

    Raises:
        HTTPException (status_code=400): If the user with the specified ID is not found.

    """

    user = db.session.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=400,
                            detail="User not found")

    organisation = Organisation.find_or_create_organisation(db.session, user)
    Project.find_or_create_default_project(db.session, organisation.id)
    return organisation


@router.get("/llm_models")
def get_llm_models(organisation=Depends(get_user_organisation)):
    """
    Get all the llm models associated with an organisation.

    Args:
        organisation: Organisation data.
    """

    model_api_key = db.session.query(Configuration).filter(Configuration.organisation_id == organisation.id,
                                                           Configuration.key == "model_api_key").first()
    model_source = db.session.query(Configuration).filter(Configuration.organisation_id == organisation.id,
                                                          Configuration.key == "model_source").first()

    if model_api_key is None or model_source is None:
        raise HTTPException(status_code=400,
                            detail="Organisation not found")

    decrypted_api_key = decrypt_data(model_api_key.value)
    model = build_model_with_api_key(model_source.value, decrypted_api_key)
    models = model.get_models() if model is not None else []

    return models


@router.get("/agent_workflows")
def agent_workflows(organisation=Depends(get_user_organisation)):
    """
    Get all the agent workflows

    Args:
        organisation: Organisation data.
    """

    agent_workflows = db.session.query(AgentWorkflow).all()
    workflows = [workflow.name for workflow in agent_workflows]

    return workflows



```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **4** class(es)
- **6** function(s)
- **20** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from datetime import datetime`
- `from fastapi import APIRouter`
- `from fastapi import HTTPException, Depends`
- `from fastapi_jwt_auth import AuthJWT`
- `from fastapi_sqlalchemy import db`
- `from pydantic import BaseModel`
- `from superagi.helper.auth import get_user_organisation`
- `from superagi.helper.auth import check_auth`
- `from superagi.helper.encyption_helper import decrypt_data`
- `from superagi.helper.tool_helper import register_toolkits`
- `from superagi.llms.google_palm import GooglePalm`
- `from superagi.llms.llm_model_factory import build_model_with_api_key`
- `from superagi.llms.openai import OpenAi`
- `from superagi.models.configuration import Configuration`
- `from superagi.models.organisation import Organisation`
- `from superagi.models.project import Project`
- `from superagi.models.user import User`
- `from superagi.lib.logger import logger`
- `from superagi.models.workflows.agent_workflow import AgentWorkflow`
- `from superagi.types.db import OrganisationIn, OrganisationOut`

### Classes

#### `OrganisationOut` (line 28)

No docstring

#### `Config` (line 35)

No docstring

#### `OrganisationIn` (line 39)

No docstring

#### `Config` (line 43)

No docstring

### Functions

#### `create_organisation(organisation: OrganisationIn,
                        Authorize: AuthJWT = Depends(check_auth)` (line 49)

Create a new organisation.

    Args:
        organisation: Organisation data.

    Returns:
        dict: Dictionary containing the created organisation.

    Raises:
        HTTPException (status_co

#### `get_organisation(organisation_id: int, Authorize: AuthJWT = Depends(check_auth)` (line 79)

Get organisation details by organisation_id.

    Args:
        organisation_id: ID of the organisation.

    Returns:
        dict: Dictionary containing the organisation details.

    Raises:
      

#### `update_organisation(organisation_id: int, organisation: OrganisationIn,
                        Authorize: AuthJWT = Depends(check_auth)` (line 101)

Update organisation details by organisation_id.

    Args:
        organisation_id: ID of the organisation.
        organisation: Updated organisation data.

    Returns:
        dict: Dictionary cont

#### `get_organisations_by_user(user_id: int)` (line 130)

Get organisations associated with a user.If Organisation does not exists a new organisation is created

    Args:
        user_id: ID of the user.

    Returns:
        dict: Dictionary containing the

#### `get_llm_models(organisation=Depends(get_user_organisation)` (line 156)

Get all the llm models associated with an organisation.

    Args:
        organisation: Organisation data.

#### `agent_workflows(organisation=Depends(get_user_organisation)` (line 181)

Get all the agent workflows

    Args:
        organisation: Organisation data.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.organisation import ClassName, function_name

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
- [superagi/llms/google_palm.py](../superagi_llms_google_palm.py_docs.md)
- [superagi/models/project.py](../superagi_models_project.py_docs.md)
- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/helper/encyption_helper.py](../superagi_helper_encyption_helper.py_docs.md)
- [superagi/llms/llm_model_factory.py](../superagi_llms_llm_model_factory.py_docs.md)
- [superagi/models/configuration.py](../superagi_models_configuration.py_docs.md)
- [superagi/models/workflows/agent_workflow.py](../superagi_models_workflows_agent_workflow.py_docs.md)
- [superagi/models/user.py](../superagi_models_user.py_docs.md)
- [superagi/helper/tool_helper.py](../superagi_helper_tool_helper.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.496322Z
