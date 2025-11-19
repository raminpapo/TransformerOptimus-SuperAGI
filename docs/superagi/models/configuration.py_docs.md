# superagi/models/configuration.py - Documentation

## File Metadata
- **Path**: `superagi/models/configuration.py`
- **Type**: .py
- **Size**: 4,628 bytes
- **Lines**: 117
- **Words**: ~391
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi import HTTPException
from sqlalchemy import Column, Integer, String,Text

from superagi.helper.encyption_helper import decrypt_data
from superagi.models.base_model import DBBaseModel
from superagi.models.organisation import Organisation
from superagi.models.project import Project
from superagi.models.models_config import ModelsConfig
from superagi.models.models import Models
from superagi.helper.encyption_helper import decrypt_data

class Configuration(DBBaseModel):
    """
    General org level configurations are stored here

    Attributes:
        id (Integer): The primary key of the configuration.
        organisation_id (Integer): The ID of the organization associated with the configuration.
        key (String): The configuration key.
        value (Text): The configuration value.
    """

    __tablename__ = 'configurations'

    id = Column(Integer, primary_key=True, autoincrement=True)
    organisation_id = Column(Integer)
    key = Column(String)
    value = Column(Text)

    def __repr__(self):
        """
        Returns a string representation of the Configuration object.

        Returns:
            str: String representation of the Configuration object.
        """

        return f"Config(id={self.id}, organisation_id={self.organisation_id}, key={self.key}, value={self.value})"


    @classmethod
    def fetch_configuration(cls, session, organisation_id: int, key: str, default_value=None) -> str:
        """
        Fetches the configuration of an agent.

        Args:
            session: The database session object.
            organisation_id (int): The ID of the organisation.
            key (str): The key of the configuration.
            default_value (str): The default value of the configuration.

        Returns:
            dict: Parsed configuration.

        """

        configuration = session.query(Configuration).filter_by(organisation_id=organisation_id, key=key).first()
        if key == "model_api_key":
            return decrypt_data(configuration.value) if configuration else default_value
        else:
            return configuration.value if configuration else default_value

    @classmethod
    def fetch_configurations(cls, session, organisation_id: int, key: str, model: str, default_value=None) -> str:
        """
        Fetches the configuration of an agent.

        Args:
            session: The database session object.
            organisation_id (int): The ID of the organisation.
            key (str): The key of the configuration.
            default_value (str): The default value of the configuration.

        Returns:
            dict: Parsed configuration.

        """
        model_provider = session.query(Models).filter(Models.org_id == organisation_id, Models.model_name == model).first()
        if not model_provider:
            raise HTTPException(status_code=404, detail="Model provider not found")

        configuration = session.query(ModelsConfig.provider, ModelsConfig.api_key).filter(ModelsConfig.org_id == organisation_id, ModelsConfig.id == model_provider.model_provider_id).first()
        if key == "model_api_key":
            return decrypt_data(configuration.api_key) if configuration else default_value
        else:
            return configuration.provider if configuration else default_value

    @classmethod
    def fetch_value_by_agent_id(cls, session, agent_id: int, key: str):
        """
        Fetches the configuration of an agent.

        Args:
            session: The database session object.
            agent_id (int): The ID of the agent.
            key (str): The key of the configuration.

        Returns:
            dict: Parsed configuration.

        """
        from superagi.models.agent import Agent
        agent = session.query(Agent).filter(Agent.id == agent_id).first()
        if not agent:
            raise HTTPException(status_code=404, detail="Agent not found")
        project = session.query(Project).filter(Project.id == agent.project_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        organisation = session.query(Organisation).filter(Organisation.id == project.organisation_id).first()
        if not organisation:
            raise HTTPException(status_code=404, detail="Organisation not found")
        config = session.query(Configuration).filter(Configuration.organisation_id == organisation.id,
                                                     Configuration.key == key).first()
        if not config:
            return None
        return config.value if config else None

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **10** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi import HTTPException`
- `from sqlalchemy import Column, Integer, String,Text`
- `from superagi.helper.encyption_helper import decrypt_data`
- `from superagi.models.base_model import DBBaseModel`
- `from superagi.models.organisation import Organisation`
- `from superagi.models.project import Project`
- `from superagi.models.models_config import ModelsConfig`
- `from superagi.models.models import Models`
- `from superagi.helper.encyption_helper import decrypt_data`
- `from superagi.models.agent import Agent`

### Classes

#### `Configuration` (line 12)

General org level configurations are stored here

    Attributes:
        id (Integer): The primary key of the configuration.
        organisation_id (Integer): The ID of the organization associated w

### Functions

#### `__repr__(self)` (line 30)

Returns a string representation of the Configuration object.

        Returns:
            str: String representation of the Configuration object.

#### `fetch_configuration(cls, session, organisation_id: int, key: str, default_value=None)` (line 42)

Fetches the configuration of an agent.

        Args:
            session: The database session object.
            organisation_id (int): The ID of the organisation.
            key (str): The key of

#### `fetch_configurations(cls, session, organisation_id: int, key: str, model: str, default_value=None)` (line 64)

Fetches the configuration of an agent.

        Args:
            session: The database session object.
            organisation_id (int): The ID of the organisation.
            key (str): The key of

#### `fetch_value_by_agent_id(cls, session, agent_id: int, key: str)` (line 89)

Fetches the configuration of an agent.

        Args:
            session: The database session object.
            agent_id (int): The ID of the agent.
            key (str): The key of the configura

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.configuration import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/project.py](../superagi_models_project.py_docs.md)
- [superagi/helper/encyption_helper.py](../superagi_helper_encyption_helper.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/models_config.py](../superagi_models_models_config.py_docs.md)
- [superagi/models/models.py](../superagi_models_models.py_docs.md)
- [superagi/models/organisation.py](../superagi_models_organisation.py_docs.md)
- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.063877Z
