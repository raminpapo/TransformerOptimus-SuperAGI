# superagi/controllers/types/agent_schedule.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/types/agent_schedule.py`
- **Type**: .py
- **Size**: 305 bytes
- **Lines**: 11
- **Words**: ~30
- **Last Modified**: See git history

---

## Original Source Code

```python
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AgentScheduleInput(BaseModel):
    agent_id: Optional[int]
    start_time: datetime
    recurrence_interval: Optional[str] = None
    expiry_date: Optional[datetime] = None
    expiry_runs: Optional[int] = -1

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **0** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from pydantic import BaseModel`
- `from typing import Optional`
- `from datetime import datetime`

### Classes

#### `AgentScheduleInput` (line 5)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.types.agent_schedule import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.560327Z
