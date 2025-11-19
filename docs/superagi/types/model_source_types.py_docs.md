# superagi/types/model_source_types.py - Documentation

## File Metadata
- **Path**: `superagi/types/model_source_types.py`
- **Type**: .py
- **Size**: 1,122 bytes
- **Lines**: 33
- **Words**: ~94
- **Last Modified**: See git history

---

## Original Source Code

```python
from enum import Enum


class ModelSourceType(Enum):
    GooglePalm = 'Google Palm'
    OpenAI = 'OpenAi'
    Replicate = 'Replicate'
    HuggingFace = 'Hugging Face'
    LocalLLM = 'Local LLM'

    @classmethod
    def get_model_source_type(cls, name):
        name = name.upper().replace(" ", "")
        for member in cls.__members__:
            if name == member.upper():
                return cls[member]
        raise ValueError(f"{name} is not a valid vector store name.")

    @classmethod
    def get_model_source_from_model(cls, model_name: str):
        open_ai_models = ['gpt-4', 'gpt-3.5-turbo', 'gpt-3.5-turbo-16k', 'gpt-4-32k']
        google_models = ['google-palm-bison-001', 'models/chat-bison-001']
        replicate_models = ['replicate-llama13b-v2-chat']
        if model_name in open_ai_models:
            return ModelSourceType.OpenAI
        if model_name in google_models:
            return ModelSourceType.GooglePalm
        if model_name in replicate_models:
            return ModelSourceType.Replicate
        return ModelSourceType.OpenAI

    def __str__(self):
        return self.value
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

- `from enum import Enum`

### Classes

#### `ModelSourceType` (line 4)

No docstring

### Functions

#### `get_model_source_type(cls, name)` (line 12)

No docstring

#### `get_model_source_from_model(cls, model_name: str)` (line 20)

No docstring

#### `__str__(self)` (line 32)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.types.model_source_types import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.585695Z
