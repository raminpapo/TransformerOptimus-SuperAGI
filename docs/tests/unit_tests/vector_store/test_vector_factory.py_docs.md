# tests/unit_tests/vector_store/test_vector_factory.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/vector_store/test_vector_factory.py`
- **Type**: .py
- **Size**: 2,532 bytes
- **Lines**: 69
- **Words**: ~143
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import patch, MagicMock
from superagi.types.vector_store_types import VectorStoreType
from superagi.vector_store.pinecone import Pinecone
from superagi.vector_store.weaviate import Weaviate
from superagi.vector_store.qdrant import Qdrant
from superagi.vector_store.vector_factory import VectorFactory
import pinecone
import weaviate


class MockPineconeIndex(pinecone.index.Index):
    pass


class MockWeaviate(Weaviate):
    pass


class MockQdrant(Qdrant):
    pass


class TestVectorFactory(unittest.TestCase):

    @patch('superagi.vector_store.vector_factory.get_config')
    @patch('superagi.vector_store.vector_factory.pinecone')
    @patch('superagi.vector_store.vector_factory.weaviate')
    @patch('superagi.vector_store.vector_factory.Qdrant')
    def test_get_vector_storage(self, mock_qdrant, mock_weaviate, mock_pinecone, mock_get_config):
        mock_get_config.return_value = 'test'
        mock_embedding_model = MagicMock()
        mock_embedding_model.get_embedding.return_value = [0.1, 0.2, 0.3]

        # Mock Pinecone index
        mock_pinecone_index = MockPineconeIndex('test_index')
        mock_pinecone.Index.return_value = mock_pinecone_index

        # Test Pinecone
        mock_pinecone.list_indexes.return_value = ['test_index']
        vector_store = VectorFactory.get_vector_storage(VectorStoreType.PINECONE, 'test_index', mock_embedding_model)
        self.assertIsInstance(vector_store, Pinecone)

        # Mock Weaviate client
        mock_weaviate_client = MagicMock()
        mock_weaviate.create_weaviate_client.return_value = mock_weaviate_client
        mock_weaviate.Weaviate = MockWeaviate

        # Test Weaviate
        vector_store = VectorFactory.get_vector_storage(VectorStoreType.WEAVIATE, 'test_index', mock_embedding_model)
        self.assertIsInstance(vector_store, Weaviate)

        # Test Qdrant
        mock_qdrant_client = MagicMock()
        mock_qdrant.create_qdrant_client.return_value = mock_qdrant_client
        mock_qdrant.Qdrant = MockQdrant

        vector_store = VectorFactory.get_vector_storage(VectorStoreType.QDRANT, 'test_index', mock_embedding_model)
        self.assertIsInstance(vector_store, Qdrant)

        # Test unsupported vector store
        with self.assertRaises(ValueError):
            VectorFactory.get_vector_storage(VectorStoreType.get_vector_store_type('Unsupported'), 'test_index',
                                             mock_embedding_model)


if __name__ == '__main__':
    unittest.main()

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **4** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import patch, MagicMock
from superagi.types.vector_store_types import VectorStoreType
from superagi.vector_store.pinecone import Pinecone
from superagi.vector_store.weaviate import Weaviate
from superagi.vector_store.qdrant import Qdrant
from superagi.vector_store.vector_factory import VectorFactory
import pinecone
import weaviate


class MockPineconeIndex`

### Classes

#### `MockPineconeIndex` (line 12)

No docstring

#### `MockWeaviate` (line 16)

No docstring

#### `MockQdrant` (line 20)

No docstring

#### `TestVectorFactory` (line 24)

No docstring

### Functions

#### `test_get_vector_storage(self, mock_qdrant, mock_weaviate, mock_pinecone, mock_get_config)` (line 30)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.vector_store.test_vector_factory import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_store/pinecone.py](../superagi_vector_store_pinecone.py_docs.md)
- [superagi/types/vector_store_types.py](../superagi_types_vector_store_types.py_docs.md)
- [superagi/vector_store/qdrant.py](../superagi_vector_store_qdrant.py_docs.md)
- [superagi/vector_store/vector_factory.py](../superagi_vector_store_vector_factory.py_docs.md)
- [superagi/vector_store/weaviate.py](../superagi_vector_store_weaviate.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.823725Z
