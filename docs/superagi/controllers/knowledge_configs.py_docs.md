# superagi/controllers/knowledge_configs.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/knowledge_configs.py`
- **Type**: .py
- **Size**: 593 bytes
- **Lines**: 16
- **Words**: ~45
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi_sqlalchemy import db
from fastapi import HTTPException, Depends, Query, status
from fastapi import APIRouter
from superagi.config.config import get_config
from superagi.helper.auth import check_auth
from superagi.models.knowledge_configs import KnowledgeConfigs
from fastapi_jwt_auth import AuthJWT

router = APIRouter()

@router.get("/marketplace/details/{knowledge_id}")
def get_marketplace_knowledge_configs(knowledge_id: int):
    knowledge_configs = db.session.query(KnowledgeConfigs).filter(KnowledgeConfigs.knowledge_id == knowledge_id).all()
    return knowledge_configs


```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **7** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi_sqlalchemy import db`
- `from fastapi import HTTPException, Depends, Query, status`
- `from fastapi import APIRouter`
- `from superagi.config.config import get_config`
- `from superagi.helper.auth import check_auth`
- `from superagi.models.knowledge_configs import KnowledgeConfigs`
- `from fastapi_jwt_auth import AuthJWT`

### Functions

#### `get_marketplace_knowledge_configs(knowledge_id: int)` (line 12)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.knowledge_configs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/models/knowledge_configs.py](../superagi_models_knowledge_configs.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.498314Z
