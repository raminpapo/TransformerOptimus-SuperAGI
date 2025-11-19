# tests/unit_tests/types/test_model_source_types.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/types/test_model_source_types.py`
- **Type**: .py
- **Size**: 1,182 bytes
- **Lines**: 29
- **Words**: ~76
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest

from superagi.types.model_source_types import ModelSourceType


def test_get_model_source_type():
    assert ModelSourceType.get_model_source_type('Google Palm') == ModelSourceType.GooglePalm
    assert ModelSourceType.get_model_source_type('OPENAI') == ModelSourceType.OpenAI

    with pytest.raises(ValueError) as excinfo:
        ModelSourceType.get_model_source_type('INVALIDSOURCE')
    assert "INVALIDSOURCE is not a valid vector store name." in str(excinfo.value)

def test_get_model_source_from_model():
    open_ai_models = ['gpt-4', 'gpt-3.5-turbo', 'gpt-3.5-turbo-16k', 'gpt-4-32k']
    google_models = ['google-palm-bison-001', 'models/chat-bison-001']

    for model in open_ai_models:
        assert ModelSourceType.get_model_source_from_model(model) == ModelSourceType.OpenAI

    for model in google_models:
        assert ModelSourceType.get_model_source_from_model(model) == ModelSourceType.GooglePalm

    assert ModelSourceType.get_model_source_from_model('unregistered-model') == ModelSourceType.OpenAI

def test_str_representation():
    assert str(ModelSourceType.GooglePalm) == 'Google Palm'
    assert str(ModelSourceType.OpenAI) == 'OpenAi'

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest

from superagi.types.model_source_types import ModelSourceType


def test_get_model_source_type`

### Functions

#### `test_get_model_source_type()` (line 6)

No docstring

#### `test_get_model_source_from_model()` (line 14)

No docstring

#### `test_str_representation()` (line 26)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.types.test_model_source_types import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/types/model_source_types.py](../superagi_types_model_source_types.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.862981Z
