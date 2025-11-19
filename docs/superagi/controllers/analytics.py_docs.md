# superagi/controllers/analytics.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/analytics.py`
- **Type**: .py
- **Size**: 4,888 bytes
- **Lines**: 107
- **Words**: ~301
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi import APIRouter, Depends, HTTPException
from superagi.helper.auth import check_auth, get_user_organisation
from superagi.apm.analytics_helper import AnalyticsHelper
from superagi.apm.event_handler import EventHandler
from superagi.apm.tools_handler import ToolsHandler
from superagi.apm.knowledge_handler import KnowledgeHandler
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db
import logging

router = APIRouter()

@router.get("/metrics", status_code=200)
def get_metrics(organisation=Depends(get_user_organisation)):
    """
    Get the total tokens, total calls, and the number of run completed.

    Returns:
        metrics: dictionary containing total tokens, total calls, and the number of runs completed.

    """
    try:
        return AnalyticsHelper(session=db.session, organisation_id=organisation.id).calculate_run_completed_metrics()
    except Exception as e:
        logging.error(f"Error while calculating metrics: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/agents/all", status_code=200)
def get_agents(organisation=Depends(get_user_organisation)):
    try:
        return AnalyticsHelper(session=db.session, organisation_id=organisation.id).fetch_agent_data()
    except Exception as e:
        logging.error(f"Error while fetching agent data: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/agents/{agent_id}", status_code=200)
def get_agent_runs(agent_id: int, organisation=Depends(get_user_organisation)):
    try:
        return AnalyticsHelper(session=db.session, organisation_id=organisation.id).fetch_agent_runs(agent_id)
    except Exception as e:
        logging.error(f"Error while fetching agent runs: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/runs/active", status_code=200)
def get_active_runs(organisation=Depends(get_user_organisation)):
    try:
        return AnalyticsHelper(session=db.session, organisation_id=organisation.id).get_active_runs()
    except Exception as e:
        logging.error(f"Error while getting active runs: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/tools/used", status_code=200)
def get_tools_used(organisation=Depends(get_user_organisation)):
    try:
        return ToolsHandler(session=db.session, organisation_id=organisation.id).calculate_tool_usage()
    except Exception as e:
        logging.error(f"Error while calculating tool usage: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/tools/{tool_name}/usage", status_code=200)
def get_tool_usage(tool_name: str, organisation=Depends(get_user_organisation)):
    try: 
        return ToolsHandler(session=db.session, organisation_id=organisation.id).get_tool_usage_by_name(tool_name)
    except Exception as e:
        if hasattr(e, 'status_code'):
            raise HTTPException(status_code=e.status_code, detail=e.detail)
        else:
            raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/knowledge/{knowledge_name}/usage", status_code=200)
def get_knowledge_usage(knowledge_name:str, organisation=Depends(get_user_organisation)):
    try: 
        return KnowledgeHandler(session=db.session, organisation_id=organisation.id).get_knowledge_usage_by_name(knowledge_name)
    except Exception as e:
        if hasattr(e, 'status_code'):
            raise HTTPException(status_code=e.status_code, detail=e.detail)
        else:
            raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/tools/{tool_name}/logs", status_code=200)
def get_tool_logs(tool_name: str, organisation=Depends(get_user_organisation)):
    try: 
        return ToolsHandler(session=db.session, organisation_id=organisation.id).get_tool_events_by_name(tool_name)
    except Exception as e:
        logging.error(f"Error while getting tool event details: {str(e)}")
        if hasattr(e, 'status_code'):
            raise HTTPException(status_code=e.status_code, detail=e.detail)
        else:
            raise HTTPException(status_code=500, detail="Internal Server Error")

@router.get("/knowledge/{knowledge_name}/logs", status_code=200)
def get_knowledge_logs(knowledge_name: str, organisation=Depends(get_user_organisation)):
    try: 
        return KnowledgeHandler(session=db.session, organisation_id=organisation.id).get_knowledge_events_by_name(knowledge_name)
    except Exception as e:
        logging.error(f"Error while getting knowledge event details: {str(e)}")
        if hasattr(e, 'status_code'):
            raise HTTPException(status_code=e.status_code, detail=e.detail)
        else:
            raise HTTPException(status_code=500, detail="Internal Server Error")
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **9** function(s)
- **9** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi import APIRouter, Depends, HTTPException`
- `from superagi.helper.auth import check_auth, get_user_organisation`
- `from superagi.apm.analytics_helper import AnalyticsHelper`
- `from superagi.apm.event_handler import EventHandler`
- `from superagi.apm.tools_handler import ToolsHandler`
- `from superagi.apm.knowledge_handler import KnowledgeHandler`
- `from fastapi_jwt_auth import AuthJWT`
- `from fastapi_sqlalchemy import db`
- `import logging

router`

### Functions

#### `get_metrics(organisation=Depends(get_user_organisation)` (line 14)

Get the total tokens, total calls, and the number of run completed.

    Returns:
        metrics: dictionary containing total tokens, total calls, and the number of runs completed.

#### `get_agents(organisation=Depends(get_user_organisation)` (line 30)

No docstring

#### `get_agent_runs(agent_id: int, organisation=Depends(get_user_organisation)` (line 39)

No docstring

#### `get_active_runs(organisation=Depends(get_user_organisation)` (line 48)

No docstring

#### `get_tools_used(organisation=Depends(get_user_organisation)` (line 57)

No docstring

#### `get_tool_usage(tool_name: str, organisation=Depends(get_user_organisation)` (line 66)

No docstring

#### `get_knowledge_usage(knowledge_name:str, organisation=Depends(get_user_organisation)` (line 77)

No docstring

#### `get_tool_logs(tool_name: str, organisation=Depends(get_user_organisation)` (line 88)

No docstring

#### `get_knowledge_logs(knowledge_name: str, organisation=Depends(get_user_organisation)` (line 99)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.analytics import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/apm/tools_handler.py](../superagi_apm_tools_handler.py_docs.md)
- [superagi/apm/knowledge_handler.py](../superagi_apm_knowledge_handler.py_docs.md)
- [superagi/apm/analytics_helper.py](../superagi_apm_analytics_helper.py_docs.md)
- [superagi/apm/event_handler.py](../superagi_apm_event_handler.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.562943Z
