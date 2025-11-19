# tests/tools/google_calendar/delete_event_test.py - Documentation

## File Metadata
- **Path**: `tests/tools/google_calendar/delete_event_test.py`
- **Type**: .py
- **Size**: 1,892 bytes
- **Lines**: 40
- **Words**: ~109
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import Mock, patch
from pydantic import ValidationError
from superagi.tools.google_calendar.delete_calendar_event import DeleteCalendarEventInput, DeleteCalendarEventTool

class TestDeleteCalendarEventInput(unittest.TestCase):
    def test_valid_input(self):
        input_data = {"event_id": "123456"}
        input_obj = DeleteCalendarEventInput(**input_data)
        self.assertEqual(input_obj.event_id, "123456")

    def test_invalid_input(self):
        input_data = {"event_id": ""}
        with self.assertRaises(ValidationError):
            DeleteCalendarEventInput(**input_data)

class TestDeleteCalendarEventTools(unittest.TestCase):
    def setUp(self):
        self.delete_tool = DeleteCalendarEventTool()
    @patch("your_module.GoogleCalendarCreds")

    def test_execute_delete_event_with_valid_id(self, mock_google_calendar_creds):
        credentials_obj = Mock()
        credentials_obj.get_credentials.return_value = {"success": True, "service": Mock()}
        mock_google_calendar_creds.return_value = credentials_obj
        self.assertEqual(self.delete_tool._execute("123456"), "Event Successfully deleted from your Google Calendar")
    @patch("your_module.GoogleCalendarCreds")

    def test_execute_delete_event_with_no_id(self, mock_google_calendar_creds):
        self.assertEqual(self.delete_tool._execute("None"), "Add Event ID to delete an event from Google Calendar")
    @patch("your_module.GoogleCalendarCreds")

    def test_execute_delete_event_with_no_credentials(self, mock_google_calendar_creds):
        credentials_obj = Mock()
        credentials_obj.get_credentials.return_value = {"success": False}
        mock_google_calendar_creds.return_value = credentials_obj
        self.assertEqual(self.delete_tool._execute("123456"), "Kindly connect to Google Calendar")

if __name__ == "__main__":
    unittest.main()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **6** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import Mock, patch
from pydantic import ValidationError
from superagi.tools.google_calendar.delete_calendar_event import DeleteCalendarEventInput, DeleteCalendarEventTool

class TestDeleteCalendarEventInput`

### Classes

#### `TestDeleteCalendarEventInput` (line 6)

No docstring

#### `TestDeleteCalendarEventTools` (line 17)

No docstring

### Functions

#### `test_valid_input(self)` (line 7)

No docstring

#### `test_invalid_input(self)` (line 12)

No docstring

#### `setUp(self)` (line 18)

No docstring

#### `test_execute_delete_event_with_valid_id(self, mock_google_calendar_creds)` (line 22)

No docstring

#### `test_execute_delete_event_with_no_id(self, mock_google_calendar_creds)` (line 29)

No docstring

#### `test_execute_delete_event_with_no_credentials(self, mock_google_calendar_creds)` (line 33)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.tools.google_calendar.delete_event_test import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/google_calendar/delete_calendar_event.py](../superagi_tools_google_calendar_delete_calendar_event.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.612273Z
