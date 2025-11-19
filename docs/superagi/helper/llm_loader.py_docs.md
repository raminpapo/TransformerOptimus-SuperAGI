# superagi/helper/llm_loader.py - Documentation

## File Metadata
- **Path**: `superagi/helper/llm_loader.py`
- **Type**: .py
- **Size**: 1,072 bytes
- **Lines**: 38
- **Words**: ~86
- **Last Modified**: See git history

---

## Original Source Code

```python
from llama_cpp import Llama
from llama_cpp import LlamaGrammar
from superagi.config.config import get_config
from superagi.lib.logger import logger


class LLMLoader:
    _instance = None
    _model = None
    _grammar = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(LLMLoader, cls).__new__(cls)
        return cls._instance

    def __init__(self, context_length):
        self.context_length = context_length

    @property
    def model(self):
        if self._model is None:
            try:
                self._model = Llama(
                    model_path="/app/local_model_path", n_ctx=self.context_length)
            except Exception as e:
                logger.error(e)
        return self._model

    @property
    def grammar(self):
        if self._grammar is None:
            try:
                self._grammar = LlamaGrammar.from_file(
                    "superagi/llms/grammar/json.gbnf")
            except Exception as e:
                logger.error(e)
        return self._grammar
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from llama_cpp import Llama`
- `from llama_cpp import LlamaGrammar`
- `from superagi.config.config import get_config`
- `from superagi.lib.logger import logger`

### Classes

#### `LLMLoader` (line 7)

No docstring

### Functions

#### `__new__(cls, *args, **kwargs)` (line 12)

No docstring

#### `__init__(self, context_length)` (line 17)

No docstring

#### `model(self)` (line 21)

No docstring

#### `grammar(self)` (line 31)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.llm_loader import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.315426Z
