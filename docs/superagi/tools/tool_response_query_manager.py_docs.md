# superagi/tools/tool_response_query_manager.py - Documentation

## File Metadata
- **Path**: `superagi/tools/tool_response_query_manager.py`
- **Type**: .py
- **Size**: 929 bytes
- **Lines**: 23
- **Words**: ~67
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy.orm import Session

from superagi.models.agent_execution_feed import AgentExecutionFeed
from superagi.vector_store.base import VectorStore

class ToolResponseQueryManager:
    def __init__(self, session: Session, agent_execution_id: int,memory:VectorStore):
        self.session = session
        self.agent_execution_id = agent_execution_id
        self.memory=memory

    def get_last_response(self, tool_name: str = None):
        return AgentExecutionFeed.get_last_tool_response(self.session, self.agent_execution_id, tool_name)

    def get_relevant_response(self, query: str,metadata:dict, top_k: int = 5):
        if self.memory is None:
            return ""
        documents = self.memory.get_matching_text(query, metadata=metadata)
        relevant_responses = ""
        for document in documents["documents"]:
            relevant_responses += document.text_content
        return relevant_responses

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

- `from sqlalchemy.orm import Session`
- `from superagi.models.agent_execution_feed import AgentExecutionFeed`
- `from superagi.vector_store.base import VectorStore`

### Classes

#### `ToolResponseQueryManager` (line 6)

No docstring

### Functions

#### `__init__(self, session: Session, agent_execution_id: int,memory:VectorStore)` (line 7)

No docstring

#### `get_last_response(self, tool_name: str = None)` (line 12)

No docstring

#### `get_relevant_response(self, query: str,metadata:dict, top_k: int = 5)` (line 15)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.tool_response_query_manager import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/vector_store/base.py](../superagi_vector_store_base.py_docs.md)
- [superagi/models/agent_execution_feed.py](../superagi_models_agent_execution_feed.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.232064Z
