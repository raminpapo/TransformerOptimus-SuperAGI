# tests/unit_tests/vector_embeddings/test_vector_embedding_factory.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/vector_embeddings/test_vector_embedding_factory.py`
- **Type**: .py
- **Size**: 1,815 bytes
- **Lines**: 36
- **Words**: ~114
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import patch
from superagi.vector_embeddings.vector_embedding_factory import VectorEmbeddingFactory

class TestVectorEmbeddingFactory(unittest.TestCase):

    @patch("superagi.vector_embeddings.pinecone.Pinecone.__init__", return_value=None)
    @patch("superagi.vector_embeddings.qdrant.Qdrant.__init__", return_value=None)
    @patch("superagi.vector_embeddings.weaviate.Weaviate.__init__", return_value=None)
    def test_build_vector_storage(self, mock_weaviate, mock_qdrant, mock_pinecone):
        test_data = {
            "1": {"id": 1, "embeds": [1,2,3], "text": "test", "chunk": "chunk", "knowledge_name": "knowledge"},
            "2": {"id": 2, "embeds": [4,5,6], "text": "test2", "chunk": "chunk2", "knowledge_name": "knowledge2"},
        }

        vector_storage = VectorEmbeddingFactory.build_vector_storage('Pinecone', test_data)

        mock_pinecone.assert_called_once_with(
            [1,2], [[1,2,3],[4,5,6]], [{"text": "test", "chunk": "chunk", "knowledge_name": "knowledge"}, {"text": "test2", "chunk": "chunk2", "knowledge_name": "knowledge2"}]
        )

        vector_storage = VectorEmbeddingFactory.build_vector_storage('Qdrant', test_data)

        mock_qdrant.assert_called_once_with(
            [1,2], [[1,2,3],[4,5,6]], [{"text": "test", "chunk": "chunk", "knowledge_name": "knowledge"}, {"text": "test2", "chunk": "chunk2", "knowledge_name": "knowledge2"}]
        )

        vector_storage = VectorEmbeddingFactory.build_vector_storage('Weaviate', test_data)

        mock_weaviate.assert_called_once_with(
            [1,2], [[1,2,3],[4,5,6]], [{"text": "test", "chunk": "chunk", "knowledge_name": "knowledge"}, {"text": "test2", "chunk": "chunk2", "knowledge_name": "knowledge2"}]
        )

if __name__ == "__main__":
    unittest.main()

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import patch
from superagi.vector_embeddings.vector_embedding_factory import VectorEmbeddingFactory

class TestVectorEmbeddingFactory`

### Classes

#### `TestVectorEmbeddingFactory` (line 5)

No docstring

### Functions

#### `test_build_vector_storage(self, mock_weaviate, mock_qdrant, mock_pinecone)` (line 10)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.vector_embeddings.test_vector_embedding_factory import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_embeddings/vector_embedding_factory.py](../superagi_vector_embeddings_vector_embedding_factory.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.623682Z
