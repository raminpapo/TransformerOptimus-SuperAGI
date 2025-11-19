# tests/unit_tests/helper/test_json_cleaner.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/helper/test_json_cleaner.py`
- **Type**: .py
- **Size**: 744 bytes
- **Lines**: 25
- **Words**: ~66
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.helper.json_cleaner import JsonCleaner
import pytest

def test_extract_json_section():
    test_str = 'Before json {"key":"value"} after json'
    result = JsonCleaner.extract_json_section(test_str)
    assert result == '{"key":"value"}'

def test_remove_escape_sequences():
    test_str = r'This is a test\nstring'
    result = JsonCleaner.remove_escape_sequences(test_str)
    assert result == 'This is a test\nstring'

def test_balance_braces():
    test_str = '{{{{"key":"value"}}'
    result = JsonCleaner.balance_braces(test_str)
    assert result == '{{{{"key":"value"}}}}'


def test_balance_braces():
    test_str = '{"key": false}'
    result = JsonCleaner.clean_boolean(test_str)
    assert result == '{"key": False}'


```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **4** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.helper.json_cleaner import JsonCleaner`
- `import pytest

def test_extract_json_section`

### Functions

#### `test_extract_json_section()` (line 4)

No docstring

#### `test_remove_escape_sequences()` (line 9)

No docstring

#### `test_balance_braces()` (line 14)

No docstring

#### `test_balance_braces()` (line 20)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.helper.test_json_cleaner import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/json_cleaner.py](../superagi_helper_json_cleaner.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.749372Z
