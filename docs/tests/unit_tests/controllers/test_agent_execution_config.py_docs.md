# tests/unit_tests/controllers/test_agent_execution_config.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/controllers/test_agent_execution_config.py`
- **Type**: .py
- **Size**: 2,613 bytes
- **Lines**: 53
- **Words**: ~154
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.agent import Agent
from superagi.models.agent_config import AgentConfiguration
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent_execution_config import AgentExecutionConfiguration

client = TestClient(app)

@pytest.fixture
def mocks():
    # Mock tool kit data for testing
    mock_agent = Agent(id=1, name="test_agent", project_id=1, description="testing", agent_workflow_id=1, is_deleted=False)
    mock_agent_config = AgentConfiguration(id=1, agent_id=1, key="test_key", value="['test']")
    mock_execution = AgentExecution(id=54, agent_id=1, name="test_execution")
    mock_execution_config = [AgentExecutionConfiguration(id=64, agent_execution_id=1, key="test_key", value="['test']")]
    return mock_agent,mock_agent_config,mock_execution,mock_execution_config


def test_get_agent_execution_configuration_not_found_failure():
    with patch('superagi.controllers.agent_execution_config.db') as mock_db:
        mock_db.session.query.return_value.filter.return_value.all.return_value = []
        mock_db.session.query.return_value.filter.return_value.first.return_value = None
        response = client.get("/agent_executions_configs/details/agent_id/1/agent_execution_id/1")

        assert response.status_code == 404
        assert response.json() == {"detail": "Agent not found"}


def test_get_agent_execution_configuration_success(mocks):
    with patch('superagi.controllers.agent_execution_config.db') as mock_db:
        mock_agent, mock_agent_config, mock_execution, mock_execution_config = mocks

        # Configure the mock objects to return the mock values
        mock_db.session.query.return_value.filter.return_value.first.return_value = mock_agent
        mock_db.session.query.return_value.filter.return_value.all.return_value = [mock_agent_config]
        mock_db.session.query.return_value.filter.return_value.order_by.return_value.first.return_value = mock_execution
        mock_db.session.query.return_value.filter.return_value.all.return_value = mock_execution_config

        # Mock the AgentExecution.get_agent_execution_from_id method to return the mock_execution object
        with patch('superagi.controllers.agent_execution_config.AgentExecution.get_agent_execution_from_id') as mock_get_exec:
            mock_get_exec.return_value = mock_execution

            response = client.get("/agent_executions_configs/details/agent_id/1/agent_execution_id/1")

            assert response.status_code == 200



```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch`
- `import pytest
from fastapi.testclient import TestClient

from main import app
from superagi.models.agent import Agent
from superagi.models.agent_config import AgentConfiguration
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent_execution_config import AgentExecutionConfiguration

client`

### Functions

#### `mocks()` (line 15)

No docstring

#### `test_get_agent_execution_configuration_not_found_failure()` (line 24)

No docstring

#### `test_get_agent_execution_configuration_success(mocks)` (line 34)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.controllers.test_agent_execution_config import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/agent_config.py](../superagi_models_agent_config.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/agent_execution_config.py](../superagi_models_agent_execution_config.py_docs.md)
- [main.py](../main.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.858122Z
