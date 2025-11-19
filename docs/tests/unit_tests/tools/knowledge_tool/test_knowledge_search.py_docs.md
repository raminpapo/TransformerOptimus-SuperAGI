# tests/unit_tests/tools/knowledge_tool/test_knowledge_search.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/knowledge_tool/test_knowledge_search.py`
- **Type**: .py
- **Size**: 1,495 bytes
- **Lines**: 27
- **Words**: ~63
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import Mock, patch
from superagi.tools.knowledge_search.knowledge_search import KnowledgeSearchTool
from pydantic.main import BaseModel

class TestKnowledgeSearchTool(unittest.TestCase):
    def setUp(self):
        self.tool = KnowledgeSearchTool()
        self.tool.toolkit_config = Mock(session=Mock())
        self.tool.agent_id = 1

    @patch('superagi.models.knowledges.Knowledges.get_knowledge_from_id')
    @patch('superagi.models.agent_config.AgentConfiguration')
    @patch('superagi.models.toolkit.Toolkit')
    @patch('superagi.models.vector_db_indices.VectordbIndices.get_vector_index_from_id')
    @patch('superagi.models.vector_dbs.Vectordbs.get_vector_db_from_id')
    @patch('superagi.models.vector_db_configs.VectordbConfigs.get_vector_db_config_from_db_id')
    @patch('superagi.models.configuration.Configuration.fetch_configuration')
    @patch('superagi.jobs.agent_executor.AgentExecutor.get_embedding')

    def test_execute(self, mock_get_embedding, mock_fetch_configuration, mock_get_vector_db_config_from_db_id, mock_get_vector_db_from_id, mock_get_vector_index_from_id, mock_Toolkit, mock_AgentConfiguration, mock_get_knowledge_from_id):
        mock_get_embedding.return_value = None
        mock_AgentConfiguration.filter.first.return_value = Mock(value=None)
        mock_get_knowledge_from_id.return_value = None
        result = self.tool._execute(query="test")
        self.assertEqual(result, "Selected Knowledge not found")

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import Mock, patch
from superagi.tools.knowledge_search.knowledge_search import KnowledgeSearchTool
from pydantic.main import BaseModel

class TestKnowledgeSearchTool`

### Classes

#### `TestKnowledgeSearchTool` (line 6)

No docstring

### Functions

#### `setUp(self)` (line 7)

No docstring

#### `test_execute(self, mock_get_embedding, mock_fetch_configuration, mock_get_vector_db_config_from_db_id, mock_get_vector_db_from_id, mock_get_vector_index_from_id, mock_Toolkit, mock_AgentConfiguration, mock_get_knowledge_from_id)` (line 21)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.knowledge_tool.test_knowledge_search import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/knowledge_search/knowledge_search.py](../superagi_tools_knowledge_search_knowledge_search.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.712201Z
