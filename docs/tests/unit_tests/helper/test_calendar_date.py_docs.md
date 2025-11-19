# tests/unit_tests/helper/test_calendar_date.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/helper/test_calendar_date.py`
- **Type**: .py
- **Size**: 3,343 bytes
- **Lines**: 81
- **Words**: ~253
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import MagicMock
from datetime import datetime, timezone
import pytz

from superagi.helper.calendar_date import CalendarDate


class TestCalendarDate(unittest.TestCase):
    def setUp(self):
        self.cd = CalendarDate()
        self.service = MagicMock()
        self.service.calendars().get().execute.return_value = {'timeZone': 'Asia/Kolkata'}

    def test_get_time_zone(self):
        time_zone = self.cd._get_time_zone(self.service)
        self.assertEqual(time_zone, 'Asia/Kolkata')

    def test_convert_to_utc(self):
        # Create a datetime object for midnight of January 1st, 2023.
        local_datetime = datetime(2023, 1, 1)

        # Use the 'US/Pacific' timezone for this example.
        local_tz = pytz.timezone('US/Pacific')

        # Call the function to convert the local datetime to UTC.
        utc_datetime = self.cd._convert_to_utc(local_datetime, local_tz)

        # Check that the converted datetime is correct.
        # Note: The 'US/Pacific' timezone is 8 hours behind UTC during standard time.
        expected_utc_datetime = datetime(2023, 1, 1, 8, 0)
        expected_utc_datetime = pytz.timezone('GMT').localize(expected_utc_datetime)
        assert utc_datetime == expected_utc_datetime

    def test_string_to_datetime(self):
        date_str = '2022-01-01'
        date_format = '%Y-%m-%d'
        date_obj = datetime.strptime(date_str, date_format)
        self.assertEqual(date_obj, self.cd._string_to_datetime(date_str, date_format))

    def test_localize_daterange(self):
        start_date, end_date = '2022-01-01', '2022-01-02'
        start_time, end_time = '10:00:00', '12:00:00'
        local_tz = pytz.timezone('Asia/Kolkata')
        start_datetime_utc, end_datetime_utc = self.cd._localize_daterange(start_date, end_date, start_time, end_time,
                                                                           local_tz)

        self.assertEqual(start_datetime_utc, datetime(2022, 1, 1, 4, 30, tzinfo=timezone.utc))
        self.assertEqual(end_datetime_utc, datetime(2022, 1, 2, 6, 30, tzinfo=timezone.utc))

    def test_datetime_to_string(self):
        date_time = datetime(2022, 1, 1, 0, 0, 0)
        date_format = '%Y-%m-%d'
        date_str = '2022-01-01'
        self.assertEqual(date_str, self.cd._datetime_to_string(date_time, date_format))

    def test_get_date_utc(self):
        start_date, end_date = '2022-01-01', '2022-01-02'
        start_time, end_time = '10:00:00', '12:00:00'
        date_utc = {
            "start_datetime_utc": "2022-01-01T04:30:00.000000Z",
            "end_datetime_utc": "2022-01-02T06:30:00.000000Z"
        }
        result = self.cd.get_date_utc(start_date, end_date, start_time, end_time, self.service)
        self.assertEqual(date_utc, result)

    def test_create_event_dates(self):
        start_date, end_date = '2022-01-01', '2022-01-02'
        start_time, end_time = '10:00:00', '12:00:00'
        date_utc = {
            "start_datetime_utc": "2022-01-01T04:30:00.000000Z",
            "end_datetime_utc": "2022-01-02T06:30:00.000000Z",
            "timeZone": "Asia/Kolkata"
        }
        result = self.cd.create_event_dates(self.service, start_date, start_time, end_date, end_time)
        self.assertEqual(date_utc, result)


if __name__ == '__main__':
    unittest.main()

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **8** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import MagicMock
from datetime import datetime, timezone
import pytz

from superagi.helper.calendar_date import CalendarDate


class TestCalendarDate`

### Classes

#### `TestCalendarDate` (line 9)

No docstring

### Functions

#### `setUp(self)` (line 10)

No docstring

#### `test_get_time_zone(self)` (line 15)

No docstring

#### `test_convert_to_utc(self)` (line 19)

No docstring

#### `test_string_to_datetime(self)` (line 35)

No docstring

#### `test_localize_daterange(self)` (line 41)

No docstring

#### `test_datetime_to_string(self)` (line 51)

No docstring

#### `test_get_date_utc(self)` (line 57)

No docstring

#### `test_create_event_dates(self)` (line 67)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.helper.test_calendar_date import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/calendar_date.py](../superagi_helper_calendar_date.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.761981Z
