# superagi/models/agent_execution_permission.py - Documentation

## File Metadata
- **Path**: `superagi/models/agent_execution_permission.py`
- **Type**: .py
- **Size**: 1,983 bytes
- **Lines**: 45
- **Words**: ~201
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, Text, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from superagi.models.base_model import DBBaseModel
from superagi.models.agent_execution import AgentExecution


class AgentExecutionPermission(DBBaseModel):
    """
    Agent Execution Permissions at each step to be approved or rejected by the user.

    Attributes:
        id (Integer): The primary key of the agent execution permission record.
        agent_execution_id (Integer): The ID of the agent execution this permission record is associated with.
        agent_id (Integer): The ID of the agent this permission record is associated with.
        status (String): The status of the agent execution permission, APPROVED, REJECTED, or PENDING.
        tool_name (String): The name of the tool or service that requires the permission.
        user_feedback (Text): Any feedback provided by the user regarding the agent execution permission.
        assistant_reply (Text): The reply or message sent back to the user by the assistant.

    Methods:
        __repr__: Returns a string representation of the AgentExecutionPermission instance.
    """
    __tablename__ = 'agent_execution_permissions'

    id = Column(Integer, primary_key=True)
    agent_execution_id = Column(Integer)
    agent_id = Column(Integer)
    status = Column(String)
    tool_name = Column(String)
    user_feedback = Column(Text)
    question = Column(Text)
    assistant_reply = Column(Text)

    def __repr__(self):
        """
        Returns a string representation of the AgentExecutionPermission instance.
        """
        return f"AgentExecutionPermission(id={self.id}, " \
               f"agent_execution_id={self.agent_execution_id}, " \
               f"agent_id={self.agent_id}, " \
               f"status={self.status}, " \
               f"tool_name={self.tool_name}, " \
               f"question={self.question}, " \
               f"response={self.user_feedback})"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **1** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, Text, String, Boolean, ForeignKey`
- `from sqlalchemy.orm import relationship`
- `from superagi.models.base_model import DBBaseModel`
- `from superagi.models.agent_execution import AgentExecution`

### Classes

#### `AgentExecutionPermission` (line 7)

Agent Execution Permissions at each step to be approved or rejected by the user.

    Attributes:
        id (Integer): The primary key of the agent execution permission record.
        agent_executio

### Functions

#### `__repr__(self)` (line 34)

Returns a string representation of the AgentExecutionPermission instance.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.agent_execution_permission import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.011454Z
