# superagi/tools/knowledge_search/knowledge_search.py - Documentation

## File Metadata
- **Path**: `superagi/tools/knowledge_search/knowledge_search.py`
- **Type**: .py
- **Size**: 3,058 bytes
- **Lines**: 60
- **Words**: ~254
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.models.agent_config import AgentConfiguration

from superagi.models.knowledges import Knowledges
from superagi.models.vector_db_indices import VectordbIndices
from superagi.models.vector_dbs import Vectordbs
from superagi.models.vector_db_configs import VectordbConfigs
from superagi.models.toolkit import Toolkit
from superagi.vector_store.vector_factory import VectorFactory
from superagi.models.configuration import Configuration
from superagi.jobs.agent_executor import AgentExecutor

from typing import Any, Type, List
from pydantic import BaseModel, Field

from superagi.tools.base_tool import BaseTool

# from superagi.tools.file.read_file import ReadFileTool


class KnowledgeSearchSchema(BaseModel):
    query: str = Field(..., description="The query to search required from knowledge search")


class KnowledgeSearchTool(BaseTool):
    name: str = "Knowledge Search"
    args_schema: Type[BaseModel] = KnowledgeSearchSchema
    agent_id: int = None
    description = (
        "A tool for performing a Knowledge search on knowledge base which might have knowledge of the task you are pursuing."
        "To find relevant info, use this tool first before using other tools."
        "If you don't find sufficient info using Knowledge tool, you may use other tools."
        "If a question is being asked, responding with context from info returned by knowledge tool is prefered."
        "Input should be a search query."
    )

    def _execute(self, query: str):
        session = self.toolkit_config.session
        toolkit = session.query(Toolkit).filter(Toolkit.id == self.toolkit_config.toolkit_id).first()
        organisation_id = toolkit.organisation_id
        knowledge_id = session.query(AgentConfiguration).filter(AgentConfiguration.agent_id == self.agent_id, AgentConfiguration.key == "knowledge").first().value
        knowledge = Knowledges.get_knowledge_from_id(session, knowledge_id)
        if knowledge is None:
            return "Selected Knowledge not found"
        vector_db_index = VectordbIndices.get_vector_index_from_id(session, knowledge.vector_db_index_id)
        vector_db = Vectordbs.get_vector_db_from_id(session, vector_db_index.vector_db_id)
        db_creds = VectordbConfigs.get_vector_db_config_from_db_id(session, vector_db.id)
        model_api_key = self.get_tool_config('OPENAI_API_KEY')
        model_source = 'OpenAI'
        embedding_model = AgentExecutor.get_embedding(model_source, model_api_key)
        try:
            if vector_db_index.state == "Custom":
                filters = None
            if vector_db_index.state == "Marketplace":
                filters = {"knowledge_name": knowledge.name}
            vector_db_storage = VectorFactory.build_vector_storage(vector_db.db_type, vector_db_index.name, embedding_model, **db_creds)
            search_result = vector_db_storage.get_matching_text(query, metadata=filters)
            return f"Result: \n{search_result['search_res']}"
        except Exception as err:
            return f"Error fetching text: {err}"
        
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **13** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.models.agent_config import AgentConfiguration`
- `from superagi.models.knowledges import Knowledges`
- `from superagi.models.vector_db_indices import VectordbIndices`
- `from superagi.models.vector_dbs import Vectordbs`
- `from superagi.models.vector_db_configs import VectordbConfigs`
- `from superagi.models.toolkit import Toolkit`
- `from superagi.vector_store.vector_factory import VectorFactory`
- `from superagi.models.configuration import Configuration`
- `from superagi.jobs.agent_executor import AgentExecutor`
- `from typing import Any, Type, List`
- `from pydantic import BaseModel, Field`
- `from superagi.tools.base_tool import BaseTool`
- `from superagi.tools.file.read_file import ReadFileTool`

### Classes

#### `KnowledgeSearchSchema` (line 20)

No docstring

#### `KnowledgeSearchTool` (line 24)

No docstring

### Functions

#### `_execute(self, query: str)` (line 36)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.knowledge_search.knowledge_search import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/models/knowledges.py](../superagi_models_knowledges.py_docs.md)
- [superagi/models/agent_config.py](../superagi_models_agent_config.py_docs.md)
- [superagi/models/configuration.py](../superagi_models_configuration.py_docs.md)
- [superagi/vector_store/vector_factory.py](../superagi_vector_store_vector_factory.py_docs.md)
- [superagi/models/vector_dbs.py](../superagi_models_vector_dbs.py_docs.md)
- [superagi/models/vector_db_indices.py](../superagi_models_vector_db_indices.py_docs.md)
- [superagi/jobs/agent_executor.py](../superagi_jobs_agent_executor.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/tools/file/read_file.py](../superagi_tools_file_read_file.py_docs.md)
- [superagi/models/toolkit.py](../superagi_models_toolkit.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.205307Z
