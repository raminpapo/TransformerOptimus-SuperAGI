# tests/tools/google_calendar/list_events_test.py - Documentation

## File Metadata
- **Path**: `tests/tools/google_calendar/list_events_test.py`
- **Type**: .py
- **Size**: 2,133 bytes
- **Lines**: 65
- **Words**: ~136
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from datetime import datetime
from unittest.mock import MagicMock, patch
from pydantic import ValidationError
from superagi.tools.google_calendar.list_calendar_events import ListCalendarEventsInput, ListCalendarEventsTool
from superagi.helper.google_calendar_creds import GoogleCalendarCreds
from superagi.helper.calendar_date import CalendarDate

class TestListCalendarEventsInput(unittest.TestCase):
    
    def test_valid_input(self):
        input_data = {
            "start_time": "20:00:00",
            "start_date": "2022-11-10",
            "end_date": "2022-11-11",
            "end_time": "22:00:00",
        }
        try:
            ListCalendarEventsInput(**input_data)
            validation_passed = True
        except ValidationError:
            validation_passed = False
        self.assertEqual(validation_passed, True)
    
    def test_invalid_input(self):
        input_data = {
            "start_time": "invalid time",
            "start_date": "invalid date",
            "end_date": "another invalid date",
            "end_time": "another invalid time",
        }
        with self.assertRaises(ValidationError):
            ListCalendarEventsInput(**input_data)

class TestListCalendarEventsTool(unittest.TestCase):
    @patch.object(GoogleCalendarCreds, 'get_credentials')
    @patch.object(CalendarDate, 'get_date_utc')
    
    def test_without_events(self, mock_get_date_utc, mock_get_credentials):
        tool = ListCalendarEventsTool()
        mock_get_credentials.return_value = {
            "success": True,
            "service": MagicMock()
        }
        mock_service = mock_get_credentials()["service"]
        mock_service.events().list().execute.return_value = {}
        mock_get_date_utc.return_value = {
            'start_datetime_utc': datetime.now().isoformat(),
            'end_datetime_utc': datetime.now().isoformat()
        }
        result = tool._execute('20:00:00', '2022-11-10', '2022-11-11', '22:00:00')
        self.assertEqual(result, "No events found for the given date and time range.")

if __name__ == "__main__":
    unittest.main()










```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from datetime import datetime
from unittest.mock import MagicMock, patch
from pydantic import ValidationError
from superagi.tools.google_calendar.list_calendar_events import ListCalendarEventsInput, ListCalendarEventsTool
from superagi.helper.google_calendar_creds import GoogleCalendarCreds
from superagi.helper.calendar_date import CalendarDate

class TestListCalendarEventsInput`

### Classes

#### `TestListCalendarEventsInput` (line 9)

No docstring

#### `TestListCalendarEventsTool` (line 35)

No docstring

### Functions

#### `test_valid_input(self)` (line 11)

No docstring

#### `test_invalid_input(self)` (line 25)

No docstring

#### `test_without_events(self, mock_get_date_utc, mock_get_credentials)` (line 39)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.tools.google_calendar.list_events_test import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/google_calendar_creds.py](../superagi_helper_google_calendar_creds.py_docs.md)
- [superagi/helper/calendar_date.py](../superagi_helper_calendar_date.py_docs.md)
- [superagi/tools/google_calendar/list_calendar_events.py](../superagi_tools_google_calendar_list_calendar_events.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.614194Z
