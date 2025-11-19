# superagi/vector_store/pinecone.py - Documentation

## File Metadata
- **Path**: `superagi/vector_store/pinecone.py`
- **Type**: .py
- **Size**: 5,120 bytes
- **Lines**: 148
- **Words**: ~484
- **Last Modified**: See git history

---

## Original Source Code

```python
import uuid

from superagi.vector_store.document import Document
from superagi.vector_store.base import VectorStore
from typing import Any, Callable, Optional, Iterable, List

from superagi.vector_store.embedding.base import BaseEmbedding


class Pinecone(VectorStore):
    """
    Pinecone vector store.

    Attributes:
        index : The pinecone index.
        embedding_model : The embedding model.
        text_field : The text field is the name of the field where the corresponding text for an embedding is stored.
        namespace : The namespace.
    """
    def __init__(
            self,
            index: Any,
            embedding_model: Optional[Any] = None,
            text_field: Optional[str] = 'text',
            namespace: Optional[str] = '',
    ):
        try:
            import pinecone
        except ImportError:
            raise ValueError("Please install pinecone to use this vector store.")

        if not isinstance(index, pinecone.index.Index):
            raise ValueError("Please provide a valid pinecone index.")

        self.index = index
        self.embedding_model = embedding_model
        self.text_field = text_field
        self.namespace = namespace

    def add_texts(
            self,
            texts: Iterable[str],
            metadatas: Optional[list[dict]] = None,
            ids: Optional[list[str]] = None,
            namespace: Optional[str] = None,
            batch_size: int = 32,
            **kwargs: Any,
    ) -> list[str]:
        """
        Add texts to the vector store.

        Args:
            texts : The texts to add.
            metadatas : The metadatas to add.
            ids : The ids to add.
            namespace : The namespace to add.
            batch_size : The batch size to add.
            **kwargs : The keyword arguments to add.

        Returns:
            The list of ids vectors stored in pinecone.
        """
        if namespace is None:
            namespace = self.namespace

        vectors = []
        ids = ids or [str(uuid.uuid4()) for _ in texts]
        if len(ids) < len(texts):
            raise ValueError("Number of ids must match number of texts.")

        for text, id in zip(texts, ids):
            metadata = metadatas.pop(0) if metadatas else {}
            metadata[self.text_field] = text
            vectors.append((id, self.embedding_model.get_embedding(text), metadata))

        self.add_embeddings_to_vector_db({"vectors": vectors})
        return ids

    def get_matching_text(self, query: str, top_k: int = 5, metadata: Optional[dict] = None, **kwargs: Any) -> List[Document]:
        """
        Return docs most similar to query using specified search type.

        Args:
            query : The query to search.
            top_k : The top k to search.
            **kwargs : The keyword arguments to search.

        Returns:
            The list of documents most similar to the query
        """
        namespace = kwargs.get("namespace", self.namespace)
        filters = {}
        if metadata is not None:
            for key in metadata.keys():
                filters[key] = {"$eq": metadata[key]}
        embed_text = self.embedding_model.get_embedding(query)
        res = self.index.query(embed_text, filter=filters, top_k=top_k, namespace=namespace,include_metadata=True)
        search_res = self._get_search_text(res, query)

        documents = self._build_documents(res)
        return {"documents": documents, "search_res": search_res}

    def get_index_stats(self) -> dict:
        """
        Returns:
            Stats or Information about an index
        """
        index_stats = self.index.describe_index_stats()
        dimensions = index_stats.dimension
        vector_count = index_stats.total_vector_count
        return {"dimensions": dimensions, "vector_count": vector_count}

    def add_embeddings_to_vector_db(self, embeddings: dict) -> None:
        """Upserts embeddings to the given vector store"""
        try:
            self.index.upsert(vectors=embeddings['vectors'])
        except Exception as err:
            raise err

    def delete_embeddings_from_vector_db(self, ids: List[str]) -> None:
        """Deletes embeddings from the given vector store"""
        try:
            self.index.delete(ids=ids)
        except Exception as err:
            raise err

    def _build_documents(self, results: List[dict]):
        try:
            documents = []
            for doc in results['matches']:
                documents.append(
                    Document(
                        text_content=doc['metadata'][self.text_field],
                        metadata=doc['metadata'],
                    )
                )
            return documents
        except Exception as err:
            raise err

    def _get_search_text(self, results: List[dict], query: str):
        contexts = [item['metadata']['text'] for item in results['matches']]
        i = 0
        search_res = f"Query: {query}\n"
        for context in contexts:
            search_res += f"Chunk{i}: \n{context}\n"
            i += 1
        return search_res
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **8** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import uuid

from superagi.vector_store.document import Document
from superagi.vector_store.base import VectorStore
from typing import Any, Callable, Optional, Iterable, List

from superagi.vector_store.embedding.base import BaseEmbedding


class Pinecone`
- `import pinecone
        except ImportError`

### Classes

#### `Pinecone` (line 10)

Pinecone vector store.

    Attributes:
        index : The pinecone index.
        embedding_model : The embedding model.
        text_field : The text field is the name of the field where the corres

### Functions

#### `__init__(self,
            index: Any,
            embedding_model: Optional[Any] = None,
            text_field: Optional[str] = 'text',
            namespace: Optional[str] = '',)` (line 20)

No docstring

#### `add_texts(self,
            texts: Iterable[str],
            metadatas: Optional[list[dict]] = None,
            ids: Optional[list[str]] = None,
            namespace: Optional[str] = None,
            batch_size: int = 32,
            **kwargs: Any,)` (line 40)

Add texts to the vector store.

        Args:
            texts : The texts to add.
            metadatas : The metadatas to add.
            ids : The ids to add.
            namespace : The namespac

#### `get_matching_text(self, query: str, top_k: int = 5, metadata: Optional[dict] = None, **kwargs: Any)` (line 79)

Return docs most similar to query using specified search type.

        Args:
            query : The query to search.
            top_k : The top k to search.
            **kwargs : The keyword argum

#### `get_index_stats(self)` (line 103)

Returns:
            Stats or Information about an index

#### `add_embeddings_to_vector_db(self, embeddings: dict)` (line 113)

Upserts embeddings to the given vector store

#### `delete_embeddings_from_vector_db(self, ids: List[str])` (line 120)

Deletes embeddings from the given vector store

#### `_build_documents(self, results: List[dict])` (line 127)

No docstring

#### `_get_search_text(self, results: List[dict], query: str)` (line 141)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.vector_store.pinecone import ClassName, function_name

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
- [superagi/vector_store/embedding/base.py](../superagi_vector_store_embedding_base.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.472740Z
