# superagi/vector_store/base.py - Documentation

## File Metadata
- **Path**: `superagi/vector_store/base.py`
- **Type**: .py
- **Size**: 1,396 bytes
- **Lines**: 38
- **Words**: ~140
- **Last Modified**: See git history

---

## Original Source Code

```python
import warnings
from abc import ABC, abstractmethod
from typing import Any, Iterable, List, Optional, Tuple
from superagi.vector_store.document import Document


class VectorStore(ABC):
    @abstractmethod
    def add_texts(
            self,
            texts: Iterable[str],
            metadatas: Optional[List[dict]] = None,
            **kwargs: Any,
    ) -> List[str]:
        """Add texts to the vector store."""

    @abstractmethod
    def get_matching_text(self, query: str, top_k: int, metadata: Optional[dict], **kwargs: Any) -> List[Document]:
        """Return docs most similar to query using specified search type."""

    def add_documents(self, documents: List[Document], **kwargs: Any) -> List[str]:
        """Run more documents through the embeddings and add to the vectorstore.
        """
        texts = [doc.text_content for doc in documents]
        metadatas = [doc.metadata for doc in documents]
        return self.add_texts(texts, metadatas, **kwargs)
    
    @abstractmethod
    def get_index_stats(self) -> dict:
        """Returns stats or information of an index"""
    
    @abstractmethod
    def add_embeddings_to_vector_db(self, embeddings: dict) -> None:
        """Add embeddings to the vector store."""
    
    @abstractmethod
    def delete_embeddings_from_vector_db(self,ids: List[str]) -> None:
        """Delete embeddings from the vector store."""
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import warnings
from abc import ABC, abstractmethod
from typing import Any, Iterable, List, Optional, Tuple
from superagi.vector_store.document import Document


class VectorStore`

### Classes

#### `VectorStore` (line 7)

No docstring

### Functions

#### `add_texts(self,
            texts: Iterable[str],
            metadatas: Optional[List[dict]] = None,
            **kwargs: Any,)` (line 9)

Add texts to the vector store.

#### `get_matching_text(self, query: str, top_k: int, metadata: Optional[dict], **kwargs: Any)` (line 18)

Return docs most similar to query using specified search type.

#### `add_documents(self, documents: List[Document], **kwargs: Any)` (line 21)

Run more documents through the embeddings and add to the vectorstore.

#### `get_index_stats(self)` (line 29)

Returns stats or information of an index

#### `add_embeddings_to_vector_db(self, embeddings: dict)` (line 33)

Add embeddings to the vector store.

#### `delete_embeddings_from_vector_db(self,ids: List[str])` (line 37)

Delete embeddings from the vector store.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.vector_store.base import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_store/document.py](../superagi_vector_store_document.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.461054Z
