# superagi/controllers/agent_workflow.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/agent_workflow.py`
- **Type**: .py
- **Size**: 703 bytes
- **Lines**: 30
- **Words**: ~59
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi import APIRouter
from fastapi import Depends
from fastapi_sqlalchemy import db

from superagi.helper.auth import get_user_organisation
from superagi.models.workflows.agent_workflow import AgentWorkflow

router = APIRouter()


@router.get("/list", status_code=201)
def list_workflows(organisation=Depends(get_user_organisation)):
    """
    Lists agent workflows.

    Args:
        organisation: User's organisation.

    Returns:
        list: A list of dictionaries representing the agent workflows.

    """

    workflows = db.session.query(AgentWorkflow).all()

    output_json = []
    for workflow in workflows:
        output_json.append(workflow.to_dict())
    return output_json

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi import APIRouter`
- `from fastapi import Depends`
- `from fastapi_sqlalchemy import db`
- `from superagi.helper.auth import get_user_organisation`
- `from superagi.models.workflows.agent_workflow import AgentWorkflow`

### Functions

#### `list_workflows(organisation=Depends(get_user_organisation)` (line 12)

Lists agent workflows.

    Args:
        organisation: User's organisation.

    Returns:
        list: A list of dictionaries representing the agent workflows.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.agent_workflow import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/models/workflows/agent_workflow.py](../superagi_models_workflows_agent_workflow.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.513667Z
