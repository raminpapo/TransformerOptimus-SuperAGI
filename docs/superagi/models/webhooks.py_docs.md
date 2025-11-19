# superagi/models/webhooks.py - Documentation

## File Metadata
- **Path**: `superagi/models/webhooks.py`
- **Type**: .py
- **Size**: 598 bytes
- **Lines**: 24
- **Words**: ~48
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, Text, String, Boolean, ForeignKey,JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import JSONB
from superagi.models.base_model import DBBaseModel
from superagi.models.agent_execution import AgentExecution

class Webhooks(DBBaseModel):
    """

    Attributes:
        

    Methods:
    """
    __tablename__ = 'webhooks'

    id = Column(Integer, primary_key=True)
    name=Column(String)
    org_id = Column(Integer)
    url = Column(String)
    headers=Column(JSON)
    is_deleted=Column(Boolean)
    filters=Column(JSON)

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **0** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, Text, String, Boolean, ForeignKey,JSON`
- `from sqlalchemy.orm import relationship`
- `from sqlalchemy.dialects.postgresql import JSONB`
- `from superagi.models.base_model import DBBaseModel`
- `from superagi.models.agent_execution import AgentExecution`

### Classes

#### `Webhooks` (line 7)

Attributes:
        

    Methods:

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.webhooks import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.044097Z
