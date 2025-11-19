# superagi/resource_manager/llama_vector_store_factory.py - Documentation

## File Metadata
- **Path**: `superagi/resource_manager/llama_vector_store_factory.py`
- **Type**: .py
- **Size**: 2,602 bytes
- **Lines**: 60
- **Words**: ~168
- **Last Modified**: See git history

---

## Original Source Code

```python
from llama_index.vector_stores.types import VectorStore

from superagi.config.config import get_config
from superagi.types.vector_store_types import VectorStoreType


class LlamaVectorStoreFactory:
    """
    Factory class to create vector stores based on the vector_store_name

    :param vector_store_name: VectorStoreType
    :param index_name: str

    :return: VectorStore object
    """
    def __init__(self, vector_store_name: VectorStoreType, index_name: str):
        self.vector_store_name = vector_store_name
        self.index_name = index_name

    def get_vector_store(self) -> VectorStore:
        """
        Returns the vector store based on the vector_store_name

        :return: VectorStore object
        """
        if self.vector_store_name == VectorStoreType.PINECONE:
            from llama_index.vector_stores import PineconeVectorStore
            return PineconeVectorStore(self.index_name)

        if self.vector_store_name == VectorStoreType.REDIS:
            redis_url = get_config("REDIS_VECTOR_STORE_URL") or "redis://super__redis:6379"
            from llama_index.vector_stores import RedisVectorStore
            return RedisVectorStore(
                index_name=self.index_name,
                redis_url=redis_url,
                metadata_fields=["agent_id", "resource_id"]
            )

        if self.vector_store_name == VectorStoreType.CHROMA:
            from llama_index.vector_stores import ChromaVectorStore
            import chromadb
            from chromadb.config import Settings
            chroma_host_name = get_config("CHROMA_HOST_NAME") or "localhost"
            chroma_port = get_config("CHROMA_PORT") or 8000
            chroma_client = chromadb.Client(
                Settings(chroma_api_impl="rest", chroma_server_host=chroma_host_name,
                         chroma_server_http_port=chroma_port))
            chroma_collection = chroma_client.get_or_create_collection(self.index_name)
            return ChromaVectorStore(chroma_collection)

        if self.vector_store_name == VectorStoreType.QDRANT:
            from llama_index.vector_stores import QdrantVectorStore
            qdrant_host_name = get_config("QDRANT_HOST_NAME") or "localhost"
            qdrant_port = get_config("QDRANT_PORT") or 6333
            from qdrant_client import QdrantClient
            qdrant_client = QdrantClient(host=qdrant_host_name, port=qdrant_port)
            return QdrantVectorStore(client=qdrant_client, collection_name=self.index_name)

        raise ValueError(str(self.vector_store_name) + " vector store is not supported yet.")

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **9** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from llama_index.vector_stores.types import VectorStore`
- `from superagi.config.config import get_config`
- `from superagi.types.vector_store_types import VectorStoreType`
- `from llama_index.vector_stores import PineconeVectorStore`
- `from llama_index.vector_stores import RedisVectorStore`
- `from llama_index.vector_stores import ChromaVectorStore`
- `import chromadb
            from chromadb.config import Settings
            chroma_host_name`
- `from llama_index.vector_stores import QdrantVectorStore`
- `from qdrant_client import QdrantClient`

### Classes

#### `LlamaVectorStoreFactory` (line 7)

Factory class to create vector stores based on the vector_store_name

    :param vector_store_name: VectorStoreType
    :param index_name: str

    :return: VectorStore object

### Functions

#### `__init__(self, vector_store_name: VectorStoreType, index_name: str)` (line 16)

No docstring

#### `get_vector_store(self)` (line 20)

Returns the vector store based on the vector_store_name

        :return: VectorStore object

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.resource_manager.llama_vector_store_factory import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/types/vector_store_types.py](../superagi_types_vector_store_types.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:29.991018Z
