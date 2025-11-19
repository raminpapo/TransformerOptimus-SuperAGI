# superagi/models/events.py - Documentation

## File Metadata
- **Path**: `superagi/models/events.py`
- **Type**: .py
- **Size**: 1,356 bytes
- **Lines**: 36
- **Words**: ~133
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String, DateTime, Sequence
from sqlalchemy.dialects.postgresql import JSONB
from superagi.models.base_model import DBBaseModel
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Event(DBBaseModel):
    """
    Represents an Event record in the database.

    Attributes:
        id (Integer): The unique identifier of the event.
        event_name (String): The name of the event.
        event_value (Integer): The value of the event.
        event_property (JSONB): The JSON object representing additional attributes of the event.
        agent_id (Integer): The ID of the agent.
        org_id (Integer): The ID of the organisation.
    """
    __tablename__ = 'events'

    id = Column(Integer, primary_key=True)
    event_name = Column(String, nullable=False)
    event_value = Column(Integer, nullable=False)
    event_property = Column(JSONB, nullable=True)
    agent_id = Column(Integer, nullable=True)
    org_id = Column(Integer, nullable=True)

    def __repr__(self):
        """
        Returns a string representation of the Event instance.
        """
        return f"Event(id={self.id}, event_name={self.event_name}, " \
               f"event_value={self.event_value}, " \
               f"agent_id={self.agent_id}, " \
               f"org_id={self.org_id})"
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

- `from sqlalchemy import Column, Integer, String, DateTime, Sequence`
- `from sqlalchemy.dialects.postgresql import JSONB`
- `from superagi.models.base_model import DBBaseModel`
- `from sqlalchemy.ext.declarative import declarative_base`

### Classes

#### `Event` (line 8)

Represents an Event record in the database.

    Attributes:
        id (Integer): The unique identifier of the event.
        event_name (String): The name of the event.
        event_value (Integer)

### Functions

#### `__repr__(self)` (line 29)

Returns a string representation of the Event instance.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.events import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.053477Z
