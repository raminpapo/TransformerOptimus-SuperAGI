# superagi/controllers/types/agent_execution_config.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/types/agent_execution_config.py`
- **Type**: .py
- **Size**: 786 bytes
- **Lines**: 32
- **Words**: ~66
- **Last Modified**: See git history

---

## Original Source Code

```python
import datetime
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime


class AgentRunIn(BaseModel):
    status: Optional[str]
    name: Optional[str]
    agent_id: Optional[int]
    last_execution_time: Optional[datetime]
    num_of_calls: Optional[int]
    num_of_tokens: Optional[int]
    current_step_id: Optional[int]
    permission_id: Optional[int]
    goal: Optional[List[str]]
    instruction: Optional[List[str]]
    agent_workflow: str
    constraints: List[str]
    toolkits: List[int]
    tools: List[int]
    exit: str
    iteration_interval: int
    model: str
    permission_type: str
    LTM_DB: str
    max_iterations: int
    user_timezone: Optional[str]
    knowledge: Optional[int]

    class Config:
        orm_mode = True
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **0** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import datetime
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime


class AgentRunIn`

### Classes

#### `AgentRunIn` (line 7)

No docstring

#### `Config` (line 31)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.types.agent_execution_config import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.558978Z
