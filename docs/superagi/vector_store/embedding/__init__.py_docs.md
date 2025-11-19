# superagi/vector_store/embedding/__init__.py - Documentation

## File Metadata
- **Path**: `superagi/vector_store/embedding/__init__.py`
- **Type**: .py
- **Size**: 177 bytes
- **Lines**: 4
- **Words**: ~12
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.vector_store.embedding.openai import OpenAiEmbedding
from superagi.vector_store.embedding.palm import PalmEmbedding

__all__ = ['OpenAiEmbedding', 'PalmEmbedding']
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **0** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.vector_store.embedding.openai import OpenAiEmbedding`
- `from superagi.vector_store.embedding.palm import PalmEmbedding`

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.vector_store.embedding.__init__ import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/vector_store/embedding/openai.py](../superagi_vector_store_embedding_openai.py_docs.md)
- [superagi/vector_store/embedding/palm.py](../superagi_vector_store_embedding_palm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.459842Z
