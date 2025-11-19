# tests/unit_tests/models/test_agent_template.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/models/test_agent_template.py`
- **Type**: .py
- **Size**: 2,840 bytes
- **Lines**: 79
- **Words**: ~218
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import Mock, patch

import requests

from superagi.models.agent_template import AgentTemplate
from superagi.models.workflows.agent_workflow import AgentWorkflow


def test_to_dict():
    agent_template = AgentTemplate(id=1, name='test', description='desc')
    result = agent_template.to_dict()
    assert result == {'id': 1, 'name': 'test', 'description': 'desc'}


def test_to_json():
    agent_template = AgentTemplate(id=1, name='test', description='desc')
    result = agent_template.to_json()
    assert result == '{"id": 1, "name": "test", "description": "desc"}'


def test_from_json():
    json_data = '{"id": 1, "name": "test", "description": "desc"}'
    agent_template = AgentTemplate.from_json(json_data)
    assert agent_template.id == 1
    assert agent_template.name == 'test'
    assert agent_template.description == 'desc'


def test_main_keys():
    keys = AgentTemplate.main_keys()
    assert isinstance(keys, list)
    assert 'goal' in keys
    assert 'instruction' in keys


@patch.object(requests, 'get')
def test_fetch_marketplace_list(mock_get):
    mock_get.return_value = Mock(status_code=200, json=lambda: [{'id': 1, 'name': 'test', 'description': 'desc'}])
    result = AgentTemplate.fetch_marketplace_list('test', 1)
    assert len(result) == 1
    assert result[0]['id'] == 1


@patch.object(requests, 'get')
def test_fetch_marketplace_detail(mock_get):
    mock_get.return_value = Mock(status_code=200, json=lambda: {'id': 1, 'name': 'test', 'description': 'desc'})
    result = AgentTemplate.fetch_marketplace_detail(1)
    assert result['id'] == 1
    assert result['name'] == 'test'
    assert result['description'] == 'desc'


def test_eval_agent_config():
    assert AgentTemplate.eval_agent_config('name', 'test') == 'test'
    assert AgentTemplate.eval_agent_config('project_id', '1') == 1
    assert AgentTemplate.eval_agent_config('goal', '["goal1", "goal2"]') == ["goal1", "goal2"]


@patch('superagi.models.agent_template.AgentTemplate.fetch_marketplace_detail')
@patch('sqlalchemy.orm.Session')
def test_clone_agent_template_from_marketplace(mock_session, mock_fetch_marketplace_detail):
    mock_fetch_marketplace_detail.return_value = {
        "id": 1,
        "name": "test",
        "description": "desc",
        "agent_workflow_name": "workflow1",
        "configs": {
            "config1": {"value": "value1"},
            "config2": {"value": "value2"}
        }
    }
    mock_session.query.return_value.filter.return_value.first.return_value = AgentWorkflow(id=1, name='workflow1')

    agent_template = AgentTemplate.clone_agent_template_from_marketplace(mock_session, 1, 1)

    assert isinstance(agent_template, AgentTemplate)
    assert agent_template.organisation_id == 1
    assert agent_template.name == 'test'
    assert agent_template.description == 'desc'
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **8** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import Mock, patch`
- `import requests

from superagi.models.agent_template import AgentTemplate
from superagi.models.workflows.agent_workflow import AgentWorkflow


def test_to_dict`

### Functions

#### `test_to_dict()` (line 9)

No docstring

#### `test_to_json()` (line 15)

No docstring

#### `test_from_json()` (line 21)

No docstring

#### `test_main_keys()` (line 29)

No docstring

#### `test_fetch_marketplace_list(mock_get)` (line 37)

No docstring

#### `test_fetch_marketplace_detail(mock_get)` (line 45)

No docstring

#### `test_eval_agent_config()` (line 53)

No docstring

#### `test_clone_agent_template_from_marketplace(mock_session, mock_fetch_marketplace_detail)` (line 61)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.models.test_agent_template import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/agent_template.py](../superagi_models_agent_template.py_docs.md)
- [superagi/models/workflows/agent_workflow.py](../superagi_models_workflows_agent_workflow.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.650730Z
