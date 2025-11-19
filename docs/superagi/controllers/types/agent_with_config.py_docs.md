# superagi/controllers/types/agent_with_config.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/types/agent_with_config.py`
- **Type**: .py
- **Size**: 1,626 bytes
- **Lines**: 65
- **Words**: ~119
- **Last Modified**: See git history

---

## Original Source Code

```python
from pydantic import BaseModel
from typing import List, Optional
from superagi.controllers.types.agent_schedule import AgentScheduleInput

class AgentConfigInput(BaseModel):
    name: str
    project_id: int
    description: str
    goal: List[str]
    instruction: List[str]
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



class AgentConfigExtInput(BaseModel):
    name: str
    description: str
    project_id: Optional[int]
    goal: List[str]
    instruction: List[str]
    agent_workflow: str
    constraints: List[str]
    tools: List[dict]
    LTM_DB:Optional[str]
    exit: Optional[str]
    permission_type: Optional[str]
    iteration_interval: int
    model: str
    schedule: Optional[AgentScheduleInput]
    max_iterations: int
    user_timezone: Optional[str]
    knowledge: Optional[int]

class AgentConfigUpdateExtInput(BaseModel):
    name: Optional[str]
    description: Optional[str]
    project_id: Optional[int]
    goal: Optional[List[str]]
    instruction: Optional[List[str]]
    agent_workflow: Optional[str]
    constraints: Optional[List[str]]
    tools: Optional[List[dict]]
    LTM_DB:Optional[str]
    exit: Optional[str]
    permission_type: Optional[str]
    iteration_interval: Optional[int]
    model: Optional[str]
    schedule: Optional[AgentScheduleInput]
    max_iterations: Optional[int]
    user_timezone: Optional[str]
    knowledge: Optional[int]



```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **0** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from pydantic import BaseModel`
- `from typing import List, Optional`
- `from superagi.controllers.types.agent_schedule import AgentScheduleInput`

### Classes

#### `AgentConfigInput` (line 5)

No docstring

#### `AgentConfigExtInput` (line 26)

No docstring

#### `AgentConfigUpdateExtInput` (line 45)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.types.agent_with_config import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/controllers/types/agent_schedule.py](../superagi_controllers_types_agent_schedule.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.554773Z
