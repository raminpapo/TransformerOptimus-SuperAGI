# superagi/models/call_logs.py - Documentation

## File Metadata
- **Path**: `superagi/models/call_logs.py`
- **Type**: .py
- **Size**: 1,463 bytes
- **Lines**: 36
- **Words**: ~140
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String
from superagi.models.base_model import DBBaseModel

class CallLogs(DBBaseModel):
    """
    Represents a Model record in the database

    Attributes:
        id (Integer): The unique identifier of the event.
        agent_execution_name (String): The name of the agent_execution.
        agent_id (Integer): The unique id of the model_provider from the models_config table.
        tokens_consumed (Integer): The number of tokens for a call.
        tool_used (String): The tool_used for the call.
        model (String): The model used for the Agent call.
        org_id (Integer): The ID of the organisation.
    """

    __tablename__ = 'call_logs'

    id = Column(Integer, primary_key=True)
    agent_execution_name = Column(String, nullable=False)
    agent_id = Column(Integer, nullable=False)
    tokens_consumed = Column(Integer, nullable=False)
    tool_used = Column(String, nullable=False)
    model = Column(String, nullable=True)
    org_id = Column(Integer, nullable=False)

    def __repr__(self):
        """
        Returns a string representation of the CallLogs instance.
        """
        return f"CallLogs(id={self.id}, agent_execution_name={self.agent_execution_name}, " \
               f"agent_id={self.agent_id}, tokens_consumed={self.tokens_consumed}, " \
               f"tool_used={self.tool_used}, " \
               f"model={self.model}, " \
               f"org_id={self.org_id})"
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **1** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `CallLogs` (line 4)

Represents a Model record in the database

    Attributes:
        id (Integer): The unique identifier of the event.
        agent_execution_name (String): The name of the agent_execution.
        age

### Functions

#### `__repr__(self)` (line 28)

Returns a string representation of the CallLogs instance.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.call_logs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.060146Z
