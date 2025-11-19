# superagi/resource_manager/resource_summary.py - Documentation

## File Metadata
- **Path**: `superagi/resource_manager/resource_summary.py`
- **Type**: .py
- **Size**: 4,446 bytes
- **Lines**: 91
- **Words**: ~276
- **Last Modified**: See git history

---

## Original Source Code

```python
from datetime import datetime
import logging
from superagi.lib.logger import logger
from superagi.models.agent import Agent
from superagi.models.agent_config import AgentConfiguration
from superagi.models.configuration import Configuration
from superagi.models.resource import Resource
from superagi.resource_manager.llama_document_summary import LlamaDocumentSummary
from superagi.resource_manager.resource_manager import ResourceManager
from superagi.types.model_source_types import ModelSourceType


class ResourceSummarizer:
    """Class to summarize a resource."""

    def __init__(self, session, agent_id: int, model: str):
        self.session = session
        self.agent_id = agent_id
        self.organisation_id = self.__get_organisation_id()
        self.model = model

    def __get_organisation_id(self):
        agent = self.session.query(Agent).filter(Agent.id == self.agent_id).first()
        organisation = agent.get_agent_organisation(self.session)
        return organisation.id

    def __get_model_api_key(self):
        return Configuration.fetch_configurations(self.session, self.organisation_id, "model_api_key", self.model)

    def __get_model_source(self):
        return Configuration.fetch_configurations(self.session, self.organisation_id, "model_source", self.model)

    def add_to_vector_store_and_create_summary(self, resource_id: int, documents: list):
        """
        Add a file to the vector store and generate a summary for it.

        Args:
            agent_id (str): ID of the agent.
            resource_id (int): ID of the resource.
            openai_api_key (str): OpenAI API key.
            documents (list): List of documents.
        """
        model_api_key = self.__get_model_api_key()
        try:
            ResourceManager(str(self.agent_id)).save_document_to_vector_store(documents, str(resource_id), model_api_key,
                                                                         self.__get_model_source())
        except Exception as e:
            logger.error("add_to_vector_store_and_create_summary: Unable to save document to vector store.", e)

    def generate_agent_summary(self, generate_all: bool = False) -> str:
        """Generate a summary of all resources for an agent."""
        agent_config_resource_summary = self.session.query(AgentConfiguration). \
            filter(AgentConfiguration.agent_id == self.agent_id,
                   AgentConfiguration.key == "resource_summary").first()
        resources = self.session.query(Resource).filter(Resource.agent_id == self.agent_id,
                                                        Resource.channel == 'INPUT').all()
        if not resources:
            return

        resource_summary = " ".join([resource.name for resource in resources])
        agent_last_resource = self.session.query(AgentConfiguration). \
            filter(AgentConfiguration.agent_id == self.agent_id,
                   AgentConfiguration.key == "last_resource_time").first()


        if agent_config_resource_summary is not None:
            agent_config_resource_summary.value = resource_summary
        else:
            agent_config_resource_summary = AgentConfiguration(agent_id=self.agent_id, key="resource_summary",
                                                               value=resource_summary)
            self.session.add(agent_config_resource_summary)
        if agent_last_resource is not None:
            agent_last_resource.value = str(resources[-1].updated_at)
        else:
            agent_last_resource = AgentConfiguration(agent_id=self.agent_id, key="last_resource_time",
                                                     value=str(resources[-1].updated_at))
            self.session.add(agent_last_resource)
        self.session.commit()

    def fetch_or_create_agent_resource_summary(self, default_summary: str):
        print(self.__get_model_source())
        if ModelSourceType.GooglePalm.value in self.__get_model_source():
            return
        self.generate_agent_summary(generate_all=True)
        agent_config_resource_summary = self.session.query(AgentConfiguration). \
            filter(AgentConfiguration.agent_id == self.agent_id,
                   AgentConfiguration.key == "resource_summary").first()
        resource_summary = agent_config_resource_summary.value if agent_config_resource_summary is not None else default_summary
        return resource_summary


```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **7** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from datetime import datetime`
- `import logging
from superagi.lib.logger import logger
from superagi.models.agent import Agent
from superagi.models.agent_config import AgentConfiguration
from superagi.models.configuration import Configuration
from superagi.models.resource import Resource
from superagi.resource_manager.llama_document_summary import LlamaDocumentSummary
from superagi.resource_manager.resource_manager import ResourceManager
from superagi.types.model_source_types import ModelSourceType


class ResourceSummarizer`

### Classes

#### `ResourceSummarizer` (line 13)

Class to summarize a resource.

### Functions

#### `__init__(self, session, agent_id: int, model: str)` (line 16)

No docstring

#### `__get_organisation_id(self)` (line 22)

No docstring

#### `__get_model_api_key(self)` (line 27)

No docstring

#### `__get_model_source(self)` (line 30)

No docstring

#### `add_to_vector_store_and_create_summary(self, resource_id: int, documents: list)` (line 33)

Add a file to the vector store and generate a summary for it.

        Args:
            agent_id (str): ID of the agent.
            resource_id (int): ID of the resource.
            openai_api_key 

#### `generate_agent_summary(self, generate_all: bool = False)` (line 50)

Generate a summary of all resources for an agent.

#### `fetch_or_create_agent_resource_summary(self, default_summary: str)` (line 80)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.resource_manager.resource_summary import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/resource_manager/llama_document_summary.py](../superagi_resource_manager_llama_document_summary.py_docs.md)
- [superagi/models/agent_config.py](../superagi_models_agent_config.py_docs.md)
- [superagi/types/model_source_types.py](../superagi_types_model_source_types.py_docs.md)
- [superagi/models/configuration.py](../superagi_models_configuration.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/resource.py](../superagi_models_resource.py_docs.md)
- [superagi/resource_manager/resource_manager.py](../superagi_resource_manager_resource_manager.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:29.983694Z
