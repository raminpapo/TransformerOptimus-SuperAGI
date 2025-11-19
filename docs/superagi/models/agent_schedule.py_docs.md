# superagi/models/agent_schedule.py - Documentation

## File Metadata
- **Path**: `superagi/models/agent_schedule.py`
- **Type**: .py
- **Size**: 2,991 bytes
- **Lines**: 72
- **Words**: ~245
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String, Date, DateTime
from superagi.models.base_model import DBBaseModel
from superagi.controllers.types.agent_schedule import AgentScheduleInput

class AgentSchedule(DBBaseModel):
    """
    Represents an Agent Scheduler record in the database.

    Attributes:
        id (Integer): The primary key of the agent scheduler record.
        agent_id (Integer): The ID of the agent being scheduled.
        start_time (DateTime): The date and time from which the agent is scheduled.
        recurrence_interval (String): Stores "none" if not recurring,
            or a time interval like '2 Weeks', '1 Month', '2 Minutes' based on input.
        expiry_date (DateTime): The date and time when the agent is scheduled to stop runs.
        expiry_runs (Integer): The number of runs before the agent expires.
        current_runs (Integer): Number of runs executed in that schedule.
        status: state in which the schedule is, "SCHEDULED" or "STOPPED" or "COMPLETED" or "TERMINATED"

    Methods:
        __repr__: Returns a string representation of the AgentSchedule instance.

    """
    __tablename__ = 'agent_schedule'

    id = Column(Integer, primary_key=True)
    agent_id = Column(Integer)
    start_time = Column(DateTime)
    next_scheduled_time =  Column(DateTime)
    recurrence_interval = Column(String)
    expiry_date = Column(DateTime)
    expiry_runs = Column(Integer)
    current_runs = Column(Integer)
    status = Column(String)

    def __repr__(self):
        """
        Returns a string representation of the AgentSchedule instance.
        """
        return f"AgentSchedule(id={self.id}, " \
               f"agent_id={self.agent_id}, " \
               f"start_time={self.start_time}, " \
               f"next_scheduled_time={self.next_scheduled_time}, " \
               f"recurrence_interval={self.recurrence_interval}, " \
               f"expiry_date={self.expiry_date}, " \
               f"expiry_runs={self.expiry_runs}), " \
               f"current_runs={self.expiry_runs}), " \
               f"status={self.status}), " 
    
    @classmethod
    def save_schedule_from_config(cls, session, db_agent, schedule_config: AgentScheduleInput):
        agent_schedule = AgentSchedule(
            agent_id=db_agent.id,
            start_time=schedule_config.start_time,
            next_scheduled_time=schedule_config.start_time,
            recurrence_interval=schedule_config.recurrence_interval,
            expiry_date=schedule_config.expiry_date,
            expiry_runs=schedule_config.expiry_runs,
            current_runs=0,
            status="SCHEDULED"
        )

        agent_schedule.agent_id = db_agent.id
        session.add(agent_schedule)
        session.commit()
        return agent_schedule
    
    @classmethod
    def find_by_agent_id(cls, session, agent_id: int):
        db_schedule=session.query(AgentSchedule).filter(AgentSchedule.agent_id == agent_id).first()
        return db_schedule

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **3** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String, Date, DateTime`
- `from superagi.models.base_model import DBBaseModel`
- `from superagi.controllers.types.agent_schedule import AgentScheduleInput`

### Classes

#### `AgentSchedule` (line 5)

Represents an Agent Scheduler record in the database.

    Attributes:
        id (Integer): The primary key of the agent scheduler record.
        agent_id (Integer): The ID of the agent being schedu

### Functions

#### `__repr__(self)` (line 36)

Returns a string representation of the AgentSchedule instance.

#### `save_schedule_from_config(cls, session, db_agent, schedule_config: AgentScheduleInput)` (line 51)

No docstring

#### `find_by_agent_id(cls, session, agent_id: int)` (line 69)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.agent_schedule import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)
- [superagi/controllers/types/agent_schedule.py](../superagi_controllers_types_agent_schedule.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.082976Z
