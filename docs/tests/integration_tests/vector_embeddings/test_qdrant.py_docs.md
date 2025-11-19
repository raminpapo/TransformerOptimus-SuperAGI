# tests/integration_tests/vector_embeddings/test_qdrant.py - Documentation

## File Metadata
- **Path**: `tests/integration_tests/vector_embeddings/test_qdrant.py`
- **Type**: .py
- **Size**: 932 bytes
- **Lines**: 30
- **Words**: ~63
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest

from superagi.vector_embeddings.qdrant import Qdrant

class TestQdrant(unittest.TestCase):

    def setUp(self):
        self.uuid = ['1234', '5678']
        self.embeds = [[0.1, 0.2, 0.3], [0.4, 0.5, 0.6]]
        self.metadata = [{'key1': 'value1'}, {'key2': 'value2'}]

        self.qdrant_obj = Qdrant(self.uuid, self.embeds, self.metadata)

    def test_init(self):
        self.assertEqual(self.qdrant_obj.uuid, self.uuid)
        self.assertEqual(self.qdrant_obj.embeds, self.embeds)
        self.assertEqual(self.qdrant_obj.metadata, self.metadata)

    def test_get_vector_embeddings_from_chunks(self):
        expected = {
            'ids': self.uuid,
            'payload': self.metadata,
            'vectors': self.embeds,
        }
        result = self.qdrant_obj.get_vector_embeddings_from_chunks()
        
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest

from superagi.vector_embeddings.qdrant import Qdrant

class TestQdrant`

### Classes

#### `TestQdrant` (line 5)

No docstring

### Functions

#### `setUp(self)` (line 7)

No docstring

#### `test_init(self)` (line 14)

No docstring

#### `test_get_vector_embeddings_from_chunks(self)` (line 19)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.integration_tests.vector_embeddings.test_qdrant import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_embeddings/qdrant.py](../superagi_vector_embeddings_qdrant.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.871458Z
