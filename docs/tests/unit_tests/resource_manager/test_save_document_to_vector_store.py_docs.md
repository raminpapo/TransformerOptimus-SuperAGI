# tests/unit_tests/resource_manager/test_save_document_to_vector_store.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/resource_manager/test_save_document_to_vector_store.py`
- **Type**: .py
- **Size**: 1,407 bytes
- **Lines**: 30
- **Words**: ~82
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch, Mock
from llama_index import VectorStoreIndex, StorageContext, Document
from superagi.resource_manager.resource_manager import ResourceManager
from superagi.resource_manager.llama_vector_store_factory import LlamaVectorStoreFactory


@patch.object(LlamaVectorStoreFactory, 'get_vector_store')
@patch.object(StorageContext, 'from_defaults')
@patch.object(VectorStoreIndex, 'from_documents')
def test_save_document_to_vector_store(mock_vc_from_docs, mock_sc_from_defaults, mock_get_vector_store):
    # Prepare test resources
    mock_vector_store = Mock()
    mock_get_vector_store.return_value = mock_vector_store
    mock_sc_from_defaults.return_value = "mock_storage_context"
    mock_vc_from_docs.return_value = "mock_index"

    resource_manager = ResourceManager("test_agent_id")
    documents = [Document(text="doc1"), Document(text="doc2")]
    resource_id = "test_resource_id"

    # Run test method
    resource_manager.save_document_to_vector_store(documents, resource_id, "test_model_api_key")

    # Validate calls
    mock_get_vector_store.assert_called_once()
    mock_sc_from_defaults.assert_called_once_with(vector_store=mock_vector_store)
    mock_vc_from_docs.assert_called_once_with(documents, storage_context="mock_storage_context")

    # Add more assertions here if needed, e.g., to check side effects
    mock_vector_store.persist.assert_called_once()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch, Mock`
- `from llama_index import VectorStoreIndex, StorageContext, Document`
- `from superagi.resource_manager.resource_manager import ResourceManager`
- `from superagi.resource_manager.llama_vector_store_factory import LlamaVectorStoreFactory`

### Functions

#### `test_save_document_to_vector_store(mock_vc_from_docs, mock_sc_from_defaults, mock_get_vector_store)` (line 10)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.resource_manager.test_save_document_to_vector_store import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/resource_manager/resource_manager.py](../superagi_resource_manager_resource_manager.py_docs.md)
- [superagi/resource_manager/llama_vector_store_factory.py](../superagi_resource_manager_llama_vector_store_factory.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.615900Z
