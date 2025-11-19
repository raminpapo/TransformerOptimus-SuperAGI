# tests/unit_tests/helper/test_time_helper.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/helper/test_time_helper.py`
- **Type**: .py
- **Size**: 763 bytes
- **Lines**: 24
- **Words**: ~63
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.helper.time_helper import get_time_difference, parse_interval_to_seconds
import pytest

def test_get_time_difference():
    timestamp1 = "2023-06-26 17:31:08.884322"
    timestamp2 = "2023-06-27 03:57:42.038497"
    expected_result = {
        "years": 0,
        "months": 0,
        "days": 0,
        "hours": 10,
        "minutes": 26
    }
    assert get_time_difference(timestamp1, timestamp2) == expected_result



def test_parse_interval_to_seconds():
    assert parse_interval_to_seconds("2 Minutes") == 120
    assert parse_interval_to_seconds("3 Hours") == 10800
    assert parse_interval_to_seconds("1 Days") == 86400
    assert parse_interval_to_seconds("7 Weeks") == 4233600
    assert parse_interval_to_seconds("2 Months") == 5184000

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.helper.time_helper import get_time_difference, parse_interval_to_seconds`
- `import pytest

def test_get_time_difference`

### Functions

#### `test_get_time_difference()` (line 4)

No docstring

#### `test_parse_interval_to_seconds()` (line 18)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.helper.test_time_helper import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/time_helper.py](../superagi_helper_time_helper.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.752909Z
