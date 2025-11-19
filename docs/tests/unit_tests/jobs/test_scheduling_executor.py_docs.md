# tests/unit_tests/jobs/test_scheduling_executor.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/jobs/test_scheduling_executor.py`
- **Type**: .py
- **Size**: 1,765 bytes
- **Lines**: 45
- **Words**: ~113
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import patch, MagicMock, ANY, PropertyMock
from superagi.models.agent import Agent
from superagi.models.agent_execution import AgentExecution
from superagi.jobs.scheduling_executor import ScheduledAgentExecutor
from datetime import datetime

@patch('superagi.worker.execute_agent.delay')
@patch('superagi.jobs.scheduling_executor.Session')
@patch('superagi.models.agent.Agent')
@patch('superagi.jobs.scheduling_executor.AgentWorkflow')
@patch('superagi.models.agent_execution.AgentExecution')
def test_execute_scheduled_agent(AgentExecutionMock, AgentWorkflowMock, AgentMock, SessionMock, execute_agent_delay_mock):
    # Arrange
    agent_id = 1
    name = 'Test Agent'

    # session setup
    session_mock = MagicMock()
    SessionMock.return_value = session_mock

    # agent setup
    mock_agent = MagicMock(spec=Agent)
    mock_agent.id = agent_id
    session_mock.query.return_value.get.return_value = mock_agent

    db_agent_execution_mock = AgentExecution(status="RUNNING",last_execution_time=datetime.now(),agent_id=agent_id, name=name, num_of_calls=0, num_of_tokens=0, current_agent_step_id=1)
    type(db_agent_execution_mock).id = PropertyMock(return_value=123)
    AgentExecutionMock.return_value = db_agent_execution_mock

    # Create a ScheduledAgentExecutor object and then call execute_scheduled_agent
    executor = ScheduledAgentExecutor()
    
    # Act
    executor.execute_scheduled_agent(agent_id, name)


    # Assert
    assert session_mock.query.called
    assert session_mock.commit.called
    execute_agent_delay_mock.assert_called_once_with(db_agent_execution_mock.id, ANY)
    args, _ = execute_agent_delay_mock.call_args
    assert isinstance(args[0], int)
    assert isinstance(args[1], datetime)

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import patch, MagicMock, ANY, PropertyMock
from superagi.models.agent import Agent
from superagi.models.agent_execution import AgentExecution
from superagi.jobs.scheduling_executor import ScheduledAgentExecutor
from datetime import datetime`

### Functions

#### `test_execute_scheduled_agent(AgentExecutionMock, AgentWorkflowMock, AgentMock, SessionMock, execute_agent_delay_mock)` (line 13)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.jobs.test_scheduling_executor import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/jobs/scheduling_executor.py](../superagi_jobs_scheduling_executor.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.738840Z
