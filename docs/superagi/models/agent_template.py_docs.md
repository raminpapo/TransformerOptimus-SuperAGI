# superagi/models/agent_template.py - Documentation

## File Metadata
- **Path**: `superagi/models/agent_template.py`
- **Type**: .py
- **Size**: 8,032 bytes
- **Lines**: 226
- **Words**: ~687
- **Last Modified**: See git history

---

## Original Source Code

```python
import json

import requests
from sqlalchemy import Column, Integer, String, Text

from superagi.lib.logger import logger
from superagi.models.agent_template_config import AgentTemplateConfig
from superagi.models.workflows.agent_workflow import AgentWorkflow
from superagi.models.base_model import DBBaseModel
from superagi.models.workflows.iteration_workflow import IterationWorkflow

marketplace_url = "https://app.superagi.com/api/"
# marketplace_url = "http://localhost:8001/"


class AgentTemplate(DBBaseModel):
    """
    Preconfigured agent templates that can be used to create agents.

    Attributes:
        id (int): The unique identifier of the agent template.
        organisation_id (int): The organization ID of the user or -1 if the template is public.
        agent_workflow_id (int): The identifier of the workflow that the agent will use.
        name (str): The name of the agent template.
        description (str): The description of the agent template.
        marketplace_template_id (int): The ID of the template in the marketplace.
    """

    __tablename__ = 'agent_templates'

    id = Column(Integer, primary_key=True)
    organisation_id = Column(Integer)
    agent_workflow_id = Column(Integer)
    name = Column(String)
    description = Column(Text)
    marketplace_template_id = Column(Integer)

    def __repr__(self):
        """
        Returns a string representation of the AgentTemplate object.

        Returns:
            str: String representation of the AgentTemplate.
        """

        return f"AgentTemplate(id={self.id}, name='{self.name}', " \
               f"description='{self.description}')"

    def to_dict(self):
        """
        Converts the AgentTemplate object to a dictionary.

        Returns:
            dict: Dictionary representation of the AgentTemplate.
        """

        return {
            'id': self.id,
            'name': self.name,
            'description': self.description
        }

    def to_json(self):
        """
        Converts the AgentTemplate object to a JSON string.

        Returns:
            str: JSON string representation of the AgentTemplate.
        """

        return json.dumps(self.to_dict())

    @classmethod
    def from_json(cls, json_data):
        """
        Creates an AgentTemplate object from a JSON string.

        Args:
            json_data (str): JSON string representing the AgentTemplate.

        Returns:
            AgentTemplate: AgentTemplate object created from the JSON string.
        """

        data = json.loads(json_data)
        return cls(
            id=data['id'],
            name=data['name'],
            description=data['description']
        )

    @classmethod
    def main_keys(cls):
        """
        Returns the main keys for fetching agent templates.

        Returns:
            list: List of main keys.
        """

        keys_to_fetch = ["goal", "instruction", "constraints", "tools", "exit", "iteration_interval", "model",
                         "permission_type", "LTM_DB", "max_iterations", "knowledge"]
        return keys_to_fetch

    @classmethod
    def fetch_marketplace_list(cls, search_str, page):
        """
        Fetches a list of agent templates from the marketplace.

        Args:
            search_str (str): The search string to filter agent templates.
            page (int): The page number of the result set.

        Returns:
            list: List of agent templates fetched from the marketplace.
        """

        headers = {'Content-Type': 'application/json'}
        response = requests.get(
            marketplace_url + "agent_templates/marketplace/list?search=" + search_str + "&page=" + str(page),
            headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return []

    @classmethod
    def fetch_marketplace_detail(cls, agent_template_id):
        """
        Fetches the details of an agent template from the marketplace.

        Args:
            agent_template_id (int): The ID of the agent template.

        Returns:
            dict: Details of the agent template fetched from the marketplace.
        """

        headers = {'Content-Type': 'application/json'}
        response = requests.get(
            marketplace_url + "agent_templates/marketplace/template_details/" + str(agent_template_id),
            headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return {}

    @classmethod
    def clone_agent_template_from_marketplace(cls, db, organisation_id: int, agent_template_id: int):
        """
        Clones an agent template from the marketplace and saves it in the database.

        Args:
            db: The database object.
            organisation_id (int): The organization ID.
            agent_template_id (int): The ID of the agent template in the marketplace.

        Returns:
            AgentTemplate: The cloned agent template object.
        """

        agent_template = AgentTemplate.fetch_marketplace_detail(agent_template_id)
        agent_workflow = db.session.query(AgentWorkflow).filter(
            AgentWorkflow.name == agent_template["agent_workflow_name"]).first()
        # keeping it backward compatible
        logger.info("agent_workflow:" + str(agent_template["agent_workflow_name"]))
        if not agent_workflow:
            workflow_id = AgentTemplate.fetch_iteration_agent_template_mapping(db.session, agent_template["agent_workflow_name"])
            agent_workflow = db.session.query(AgentWorkflow).filter(AgentWorkflow.id == workflow_id).first()

        template = AgentTemplate(organisation_id=organisation_id, agent_workflow_id=agent_workflow.id,
                                 name=agent_template["name"], description=agent_template["description"],
                                 marketplace_template_id=agent_template["id"])
        db.session.add(template)
        db.session.commit()
        db.session.flush()

        agent_configurations = []
        for key, value in agent_template["configs"].items():
            # Converting tool names to ids and saving it in agent configuration
            agent_configurations.append(
                AgentTemplateConfig(agent_template_id=template.id, key=key, value=str(value["value"])))

        db.session.add_all(agent_configurations)
        db.session.commit()
        db.session.flush()
        return template

    @classmethod
    def fetch_iteration_agent_template_mapping(cls, session, name):
        if name == "Fixed Task Queue":
            agent_workflow = AgentWorkflow.find_by_name(session, "Fixed Task Workflow")
            return agent_workflow.id

        if name == "Maintain Task Queue":
            agent_workflow = AgentWorkflow.find_by_name(session, "Dynamic Task Workflow")
            return agent_workflow.id

        if name == "Don't Maintain Task Queue" or name == "Goal Based Agent":
            agent_workflow = AgentWorkflow.find_by_name(session, "Goal Based Workflow")
            return agent_workflow.id

    @classmethod
    def eval_agent_config(cls, key, value):
        """
        Evaluates the value of an agent configuration key.

        Args:
            key (str): The key of the agent configuration.
            value (str): The value of the agent configuration.

        Returns:
            object: The evaluated value of the agent configuration.
        """

        if key in ["name", "description", "exit", "model", "permission_type", "LTM_DB"]:
            return value
        elif key in ["project_id", "memory_window", "max_iterations", "iteration_interval", "knowledge"]:
            if value is not None and value != 'None':
                return int(value)
            else:
                return None
        elif key == "goal" or key == "constraints" or key == "instruction":
            return eval(value)
        elif key == "tools":
            return [str(x) for x in eval(value)]
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **10** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json

import requests
from sqlalchemy import Column, Integer, String, Text

from superagi.lib.logger import logger
from superagi.models.agent_template_config import AgentTemplateConfig
from superagi.models.workflows.agent_workflow import AgentWorkflow
from superagi.models.base_model import DBBaseModel
from superagi.models.workflows.iteration_workflow import IterationWorkflow

marketplace_url`

### Classes

#### `AgentTemplate` (line 16)

Preconfigured agent templates that can be used to create agents.

    Attributes:
        id (int): The unique identifier of the agent template.
        organisation_id (int): The organization ID of t

### Functions

#### `__repr__(self)` (line 38)

Returns a string representation of the AgentTemplate object.

        Returns:
            str: String representation of the AgentTemplate.

#### `to_dict(self)` (line 49)

Converts the AgentTemplate object to a dictionary.

        Returns:
            dict: Dictionary representation of the AgentTemplate.

#### `to_json(self)` (line 63)

Converts the AgentTemplate object to a JSON string.

        Returns:
            str: JSON string representation of the AgentTemplate.

#### `from_json(cls, json_data)` (line 74)

Creates an AgentTemplate object from a JSON string.

        Args:
            json_data (str): JSON string representing the AgentTemplate.

        Returns:
            AgentTemplate: AgentTemplate o

#### `main_keys(cls)` (line 93)

Returns the main keys for fetching agent templates.

        Returns:
            list: List of main keys.

#### `fetch_marketplace_list(cls, search_str, page)` (line 106)

Fetches a list of agent templates from the marketplace.

        Args:
            search_str (str): The search string to filter agent templates.
            page (int): The page number of the result 

#### `fetch_marketplace_detail(cls, agent_template_id)` (line 128)

Fetches the details of an agent template from the marketplace.

        Args:
            agent_template_id (int): The ID of the agent template.

        Returns:
            dict: Details of the agen

#### `clone_agent_template_from_marketplace(cls, db, organisation_id: int, agent_template_id: int)` (line 149)

Clones an agent template from the marketplace and saves it in the database.

        Args:
            db: The database object.
            organisation_id (int): The organization ID.
            agen

#### `fetch_iteration_agent_template_mapping(cls, session, name)` (line 190)

No docstring

#### `eval_agent_config(cls, key, value)` (line 204)

Evaluates the value of an agent configuration key.

        Args:
            key (str): The key of the agent configuration.
            value (str): The value of the agent configuration.

        Ret

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.agent_template import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Uses `eval()` or `exec()` which can be a security risk if used with untrusted input.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/models/workflows/agent_workflow.py](../superagi_models_workflows_agent_workflow.py_docs.md)
- [superagi/models/workflows/iteration_workflow.py](../superagi_models_workflows_iteration_workflow.py_docs.md)
- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)
- [superagi/models/agent_template_config.py](../superagi_models_agent_template_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.013869Z
