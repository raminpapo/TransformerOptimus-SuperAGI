# tests/tools/google_calendar/event_details_test.py - Documentation

## File Metadata
- **Path**: `tests/tools/google_calendar/event_details_test.py`
- **Type**: .py
- **Size**: 3,066 bytes
- **Lines**: 57
- **Words**: ~176
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import MagicMock, patch
from pydantic import ValidationError
from superagi.tools.google_calendar.event_details_calendar import EventDetailsCalendarInput, EventDetailsCalendarTool
from superagi.helper.google_calendar_creds import GoogleCalendarCreds

class TestEventDetailsCalendarInput(unittest.TestCase):
    def test_invalid_input(self):
        with self.assertRaises(ValidationError):
            EventDetailsCalendarInput(event_id=None)
    
    def test_valid_input(self):
        input_data = EventDetailsCalendarInput(event_id="test_event_id")
        self.assertEqual(input_data.event_id, "test_event_id")

class TestEventDetailsCalendarTool(unittest.TestCase):
    def setUp(self):
        self.tool = EventDetailsCalendarTool()

    def test_no_credentials(self):
        with patch.object(GoogleCalendarCreds, 'get_credentials') as mock_get_credentials:
            mock_get_credentials.return_value = {"success": False}
            result = self.tool._execute(event_id="test_event_id")
            self.assertEqual(result, "Kindly connect to Google Calendar")

    def test_no_event_id(self):
        with patch.object(GoogleCalendarCreds, 'get_credentials') as mock_get_credentials:
            mock_get_credentials.return_value = {"success": True}
            result = self.tool._execute(event_id="None")
            self.assertEqual(result, "Add Event ID to fetch details of an event from Google Calendar")

    def test_valid_event(self):
        event_data = {
            'summary': 'Test Meeting',
            'start': {'dateTime': '2022-01-01T09:00:00'},
            'end': {'dateTime': '2022-01-01T10:00:00'},
            'attendees': [{'email': 'attendee1@example.com'},
                          {'email': 'attendee2@example.com'}]
        }
        with patch.object(GoogleCalendarCreds, 'get_credentials') as mock_get_credentials:
            with patch('your_module.base64.b64decode') as mock_b64decode:
                mock_get_credentials.return_value = {"success": True, "service": MagicMock()}
                service = mock_get_credentials.return_value["service"]
                service.events().get.return_value.execute.return_value = event_data
                mock_b64decode.return_value.decode.return_value = "decoded_event_id"
                result = self.tool._execute(event_id="test_event_id")
                mock_b64decode.assert_called_once_with("test_event_id")
                service.events().get.assert_called_once_with(calendarId="primary", eventId="decoded_event_id")
                expected_output = ("Event details for the event id 'test_event_id' is - \n"
                                   "Summary : Test Meeting\n"
                                   "Start Date and Time : 2022-01-01T09:00:00\n"
                                   "End Date and Time : 2022-01-01T10:00:00\n"
                                   "Attendees : attendee1@example.com,attendee2@example.com")
                self.assertEqual(result, expected_output)

if __name__ == '__main__':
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
from unittest.mock import MagicMock, patch
from pydantic import ValidationError
from superagi.tools.google_calendar.event_details_calendar import EventDetailsCalendarInput, EventDetailsCalendarTool
from superagi.helper.google_calendar_creds import GoogleCalendarCreds

class TestEventDetailsCalendarInput`

### Classes

#### `TestEventDetailsCalendarInput` (line 7)

No docstring

#### `TestEventDetailsCalendarTool` (line 16)

No docstring

### Functions

#### `test_invalid_input(self)` (line 8)

No docstring

#### `test_valid_input(self)` (line 12)

No docstring

#### `setUp(self)` (line 17)

No docstring

#### `test_no_credentials(self)` (line 20)

No docstring

#### `test_no_event_id(self)` (line 26)

No docstring

#### `test_valid_event(self)` (line 32)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.tools.google_calendar.event_details_test import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/google_calendar_creds.py](../superagi_helper_google_calendar_creds.py_docs.md)
- [superagi/tools/google_calendar/event_details_calendar.py](../superagi_tools_google_calendar_event_details_calendar.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.610121Z
