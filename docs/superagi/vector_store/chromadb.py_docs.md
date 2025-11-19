# superagi/vector_store/chromadb.py - Documentation

## File Metadata
- **Path**: `superagi/vector_store/chromadb.py`
- **Type**: .py
- **Size**: 3,626 bytes
- **Lines**: 110
- **Words**: ~282
- **Last Modified**: See git history

---

## Original Source Code

```python
import uuid
from typing import Any, Optional, Iterable, List

import chromadb
from chromadb import Settings

from superagi.config.config import get_config
from superagi.vector_store.base import VectorStore
from superagi.vector_store.document import Document
from superagi.vector_store.embedding.base import BaseEmbedding

def _build_chroma_client():
    chroma_host_name = get_config("CHROMA_HOST_NAME") or "localhost"
    chroma_port = get_config("CHROMA_PORT") or 8000
    return chromadb.Client(Settings(chroma_api_impl="rest", chroma_server_host=chroma_host_name,
                                    chroma_server_http_port=chroma_port))


class ChromaDB(VectorStore):
    def __init__(
            self,
            collection_name: str,
            embedding_model: BaseEmbedding,
            text_field: str,
            namespace: Optional[str] = "",
    ):
        self.client = _build_chroma_client()
        self.collection_name = collection_name
        self.embedding_model = embedding_model
        self.text_field = text_field
        self.namespace = namespace

    @classmethod
    def create_collection(cls, collection_name):
        """Create a Chroma Collection.
        Args:
        collection_name: The name of the collection to create.
        """
        chroma_client = _build_chroma_client()
        return chroma_client.get_or_create_collection(name=collection_name)

    def add_texts(
            self,
            texts: Iterable[str],
            metadatas: Optional[List[dict]] = None,
            ids: Optional[List[str]] = None,
            namespace: Optional[str] = None,
            batch_size: int = 32,
            **kwargs: Any,
    ) -> List[str]:
        """Add texts to the vector store."""
        if namespace is None:
            namespace = self.namespace

        metadatas = []
        ids = ids or [str(uuid.uuid4()) for _ in texts]
        if len(ids) < len(texts):
            raise ValueError("Number of ids must match number of texts.")

        for text, id in zip(texts, ids):
            metadata = metadatas.pop(0) if metadatas else {}
            metadata[self.text_field] = text
            metadatas.append(metadata)
        collection = self.client.get_collection(name=self.collection_name)
        collection.add(
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )

        return ids

    def get_matching_text(self, query: str, top_k: int = 5, metadata: Optional[dict] = {}, **kwargs: Any) -> List[
        Document]:
        """Return docs most similar to query using specified search type."""
        embedding_vector = self.embedding_model.get_embedding(query)
        collection = self.client.get_collection(name=self.collection_name)
        filters = {}
        for key in metadata.keys():
            filters[key] = metadata[key]
        results = collection.query(
            query_embeddings=embedding_vector,
            include=["documents"],
            n_results=top_k,
            where=filters
        )

        documents = []

        for node_id, text, metadata in zip(
                results["ids"][0],
                results["documents"][0],
                results["metadatas"][0]):
            documents.append(
                Document(
                    text_content=text,
                    metadata=metadata
                )
            )

        return documents

    def get_index_stats(self) -> dict:
        pass

    def add_embeddings_to_vector_db(self, embeddings: dict) -> None:
        pass

    def delete_embeddings_from_vector_db(self, ids: List[str]) -> None:
        pass
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **8** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import uuid
from typing import Any, Optional, Iterable, List

import chromadb
from chromadb import Settings

from superagi.config.config import get_config
from superagi.vector_store.base import VectorStore
from superagi.vector_store.document import Document
from superagi.vector_store.embedding.base import BaseEmbedding

def _build_chroma_client`

### Classes

#### `ChromaDB` (line 19)

No docstring

### Functions

#### `_build_chroma_client()` (line 12)

No docstring

#### `__init__(self,
            collection_name: str,
            embedding_model: BaseEmbedding,
            text_field: str,
            namespace: Optional[str] = "",)` (line 20)

No docstring

#### `create_collection(cls, collection_name)` (line 34)

Create a Chroma Collection.
        Args:
        collection_name: The name of the collection to create.

#### `add_texts(self,
            texts: Iterable[str],
            metadatas: Optional[List[dict]] = None,
            ids: Optional[List[str]] = None,
            namespace: Optional[str] = None,
            batch_size: int = 32,
            **kwargs: Any,)` (line 42)

Add texts to the vector store.

#### `get_matching_text(self, query: str, top_k: int = 5, metadata: Optional[dict] = {}, **kwargs: Any)` (line 73)

Return docs most similar to query using specified search type.

#### `get_index_stats(self)` (line 103)

No docstring

#### `add_embeddings_to_vector_db(self, embeddings: dict)` (line 106)

No docstring

#### `delete_embeddings_from_vector_db(self, ids: List[str])` (line 109)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.vector_store.chromadb import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_store/document.py](../superagi_vector_store_document.py_docs.md)
- [superagi/vector_store/base.py](../superagi_vector_store_base.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/vector_store/embedding/base.py](../superagi_vector_store_embedding_base.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.449095Z
