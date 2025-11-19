# superagi/vector_store/embedding/openai.py - Documentation

## File Metadata
- **Path**: `superagi/vector_store/embedding/openai.py`
- **Type**: .py
- **Size**: 981 bytes
- **Lines**: 32
- **Words**: ~63
- **Last Modified**: See git history

---

## Original Source Code

```python
import openai


class OpenAiEmbedding:
    def __init__(self, api_key, model="text-embedding-ada-002"):
        self.model = model
        self.api_key = api_key
        
    async def get_embedding_async(self, text: str):
        try:
            openai.api_key = self.api_key
            response = await openai.Embedding.create(
                                input=[text],
                engine=self.model
            )
            return response['data'][0]['embedding']
        except Exception as exception:
            return {"error": exception}    

               
    def get_embedding(self, text):
        try:
            # openai.api_key = get_config("OPENAI_API_KEY")
            response = openai.Embedding.create(
                api_key=self.api_key,
                input=[text],
                engine=self.model
            )
            return response['data'][0]['embedding']
        except Exception as exception:
            return {"error": exception}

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

- `import openai


class OpenAiEmbedding`

### Classes

#### `OpenAiEmbedding` (line 4)

No docstring

### Functions

#### `__init__(self, api_key, model="text-embedding-ada-002")` (line 5)

No docstring

#### `get_embedding_async(self, text: str)` (line 9)

No docstring

#### `get_embedding(self, text)` (line 21)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.vector_store.embedding.openai import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.458497Z
