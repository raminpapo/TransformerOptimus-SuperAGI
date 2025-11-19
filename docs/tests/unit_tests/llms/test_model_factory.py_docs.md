# tests/unit_tests/llms/test_model_factory.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/llms/test_model_factory.py`
- **Type**: .py
- **Size**: 3,255 bytes
- **Lines**: 82
- **Words**: ~213
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import Mock

from superagi.llms.google_palm import GooglePalm
from superagi.llms.hugging_face import HuggingFace
from superagi.llms.llm_model_factory import get_model, build_model_with_api_key
from superagi.llms.openai import OpenAi
from superagi.llms.replicate import Replicate


# Fixtures for the mock objects
@pytest.fixture
def mock_openai():
    return Mock(spec=OpenAi)

@pytest.fixture
def mock_replicate():
    return Mock(spec=Replicate)

@pytest.fixture
def mock_google_palm():
    return Mock(spec=GooglePalm)

@pytest.fixture
def mock_hugging_face():
    return Mock(spec=HuggingFace)

@pytest.fixture
def mock_replicate():
    return Mock(spec=Replicate)

@pytest.fixture
def mock_google_palm():
    return Mock(spec=GooglePalm)

@pytest.fixture
def mock_hugging_face():
    return Mock(spec=HuggingFace)

# Test build_model_with_api_key function
def test_build_model_with_openai(mock_openai, monkeypatch):
    monkeypatch.setattr('superagi.llms.llm_model_factory.OpenAi', mock_openai)
    model = build_model_with_api_key('OpenAi', 'fake_key')
    mock_openai.assert_called_once_with(api_key='fake_key')
    assert isinstance(model, Mock)

def test_build_model_with_replicate(mock_replicate, monkeypatch):
    monkeypatch.setattr('superagi.llms.llm_model_factory.Replicate', mock_replicate)
    model = build_model_with_api_key('Replicate', 'fake_key')
    mock_replicate.assert_called_once_with(api_key='fake_key')
    assert isinstance(model, Mock)


def test_build_model_with_openai(mock_openai, monkeypatch):
    monkeypatch.setattr('superagi.llms.llm_model_factory.OpenAi', mock_openai)  # Replace 'your_module' with the actual module name
    model = build_model_with_api_key('OpenAi', 'fake_key')
    mock_openai.assert_called_once_with(api_key='fake_key')
    assert isinstance(model, Mock)

def test_build_model_with_replicate(mock_replicate, monkeypatch):
    monkeypatch.setattr('superagi.llms.llm_model_factory.Replicate', mock_replicate)  # Replace 'your_module' with the actual module name
    model = build_model_with_api_key('Replicate', 'fake_key')
    mock_replicate.assert_called_once_with(api_key='fake_key')
    assert isinstance(model, Mock)

def test_build_model_with_google_palm(mock_google_palm, monkeypatch):
    monkeypatch.setattr('superagi.llms.llm_model_factory.GooglePalm', mock_google_palm)  # Replace 'your_module' with the actual module name
    model = build_model_with_api_key('Google Palm', 'fake_key')
    mock_google_palm.assert_called_once_with(api_key='fake_key')
    assert isinstance(model, Mock)

def test_build_model_with_hugging_face(mock_hugging_face, monkeypatch):
    monkeypatch.setattr('superagi.llms.llm_model_factory.HuggingFace', mock_hugging_face)  # Replace 'your_module' with the actual module name
    model = build_model_with_api_key('Hugging Face', 'fake_key')
    mock_hugging_face.assert_called_once_with(api_key='fake_key')
    assert isinstance(model, Mock)

def test_build_model_with_unknown_provider(capsys):  # capsys is a built-in pytest fixture for capturing print output
    model = build_model_with_api_key('Unknown', 'fake_key')
    assert model is None
    captured = capsys.readouterr()
    assert "Unknown provider." in captured.out
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **14** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import Mock

from superagi.llms.google_palm import GooglePalm
from superagi.llms.hugging_face import HuggingFace
from superagi.llms.llm_model_factory import get_model, build_model_with_api_key
from superagi.llms.openai import OpenAi
from superagi.llms.replicate import Replicate`

### Functions

#### `mock_openai()` (line 13)

No docstring

#### `mock_replicate()` (line 17)

No docstring

#### `mock_google_palm()` (line 21)

No docstring

#### `mock_hugging_face()` (line 25)

No docstring

#### `mock_replicate()` (line 29)

No docstring

#### `mock_google_palm()` (line 33)

No docstring

#### `mock_hugging_face()` (line 37)

No docstring

#### `test_build_model_with_openai(mock_openai, monkeypatch)` (line 41)

No docstring

#### `test_build_model_with_replicate(mock_replicate, monkeypatch)` (line 47)

No docstring

#### `test_build_model_with_openai(mock_openai, monkeypatch)` (line 54)

No docstring

#### `test_build_model_with_replicate(mock_replicate, monkeypatch)` (line 60)

No docstring

#### `test_build_model_with_google_palm(mock_google_palm, monkeypatch)` (line 66)

No docstring

#### `test_build_model_with_hugging_face(mock_hugging_face, monkeypatch)` (line 72)

No docstring

#### `test_build_model_with_unknown_provider(capsys)` (line 78)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.llms.test_model_factory import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/llms/google_palm.py](../superagi_llms_google_palm.py_docs.md)
- [superagi/llms/replicate.py](../superagi_llms_replicate.py_docs.md)
- [superagi/llms/llm_model_factory.py](../superagi_llms_llm_model_factory.py_docs.md)
- [superagi/llms/hugging_face.py](../superagi_llms_hugging_face.py_docs.md)
- [superagi/llms/openai.py](../superagi_llms_openai.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.815349Z
