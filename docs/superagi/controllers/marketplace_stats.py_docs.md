# superagi/controllers/marketplace_stats.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/marketplace_stats.py`
- **Type**: .py
- **Size**: 739 bytes
- **Lines**: 17
- **Words**: ~58
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi_sqlalchemy import db
from fastapi import HTTPException, Depends, Query, status
from fastapi import APIRouter
from superagi.config.config import get_config
from superagi.models.marketplace_stats import MarketPlaceStats
from superagi.models.vector_dbs import Vectordbs

router = APIRouter()

@router.get("/knowledge/downloads/{knowledge_id}")
def count_knowledge_downloads(knowledge_id: int):
    download_number = db.session.query(MarketPlaceStats).filter(MarketPlaceStats.reference_id == knowledge_id, MarketPlaceStats.reference_name == "KNOWLEDGE", MarketPlaceStats.key == "download_count").first()
    if download_number is None:
        downloads = 0
    else:
        downloads = download_number.value
    return downloads
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **6** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi_sqlalchemy import db`
- `from fastapi import HTTPException, Depends, Query, status`
- `from fastapi import APIRouter`
- `from superagi.config.config import get_config`
- `from superagi.models.marketplace_stats import MarketPlaceStats`
- `from superagi.models.vector_dbs import Vectordbs`

### Functions

#### `count_knowledge_downloads(knowledge_id: int)` (line 11)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.marketplace_stats import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/vector_dbs.py](../superagi_models_vector_dbs.py_docs.md)
- [superagi/models/marketplace_stats.py](../superagi_models_marketplace_stats.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.536123Z
