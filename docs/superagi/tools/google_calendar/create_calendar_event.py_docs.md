# superagi/tools/google_calendar/create_calendar_event.py - Documentation

## File Metadata
- **Path**: `superagi/tools/google_calendar/create_calendar_event.py`
- **Type**: .py
- **Size**: 3,590 bytes
- **Lines**: 66
- **Words**: ~360
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Any, Type
from pydantic import BaseModel, Field
from superagi.tools.base_tool import BaseTool
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from superagi.helper.google_calendar_creds import GoogleCalendarCreds
from superagi.helper.calendar_date import CalendarDate

class CreateEventCalendarInput(BaseModel):
    event_name: str = Field(..., description="Name of the event/meeting to be scheduled, if not given craete a name depending on description.")
    description: str = Field(..., description="Description of the event/meeting to be scheduled.")
    start_date: str = Field(..., description="Start date of the event to be scheduled in format 'yyyy-mm-dd', if no value is given keep the default value as 'None'.")
    start_time: str = Field(..., description="Start time of the event to be scheduled in format 'hh:mm:ss', if no value is given keep the default value as 'None'.")
    end_date: str = Field(..., description="End Date of the event to be scheduled in format 'yyyy-mm-dd', if no value is given keep the default value as 'None'.")
    end_time: str = Field(..., description="End Time of the event to be scheduled in format 'hh:mm:ss', if no value is given keep the default value as 'None'.")
    attendees: list = Field(..., description="List of attendees email ids to be invited for the event.")
    location: str = Field(..., description="Geographical location of the event. if no value is given keep the default value as 'None'")

class CreateEventCalendarTool(BaseTool):
    name: str = "Create Google Calendar Event"
    args_schema: Type[BaseModel] = CreateEventCalendarInput
    description: str = "Create an event for Google Calendar"

    def _execute(self, event_name: str, description: str, attendees: list, start_date: str = 'None', start_time: str = 'None', end_date: str = 'None', end_time: str = 'None', location: str = 'None'):
        session = self.toolkit_config.session
        toolkit_id = self.toolkit_config.toolkit_id
        service = GoogleCalendarCreds(session).get_credentials(toolkit_id)
        if service["success"]:
            service = service["service"]
        else:
            return f"Kindly connect to Google Calendar"
        date_utc = CalendarDate().create_event_dates(service, start_date, start_time, end_date, end_time)
        attendees_list = []
        for attendee in attendees:
            email_id = {
                "email": attendee
            }
            attendees_list.append(email_id)
        event = {
            "summary": event_name,
            "description": description,
            "start": {
                "dateTime": date_utc["start_datetime_utc"],
                "timeZone": date_utc["timeZone"]
            },
            "end": {
                "dateTime": date_utc["end_datetime_utc"],
                "timeZone": date_utc["timeZone"]
            },
            "attendees": attendees_list
        }
        if location != "None":
            event["location"] = location
        else:
            event["conferenceData"] = {
                "createRequest": {
                    "requestId": f"meetSample123",
                    "conferenceSolutionKey": {
                        "type": "hangoutsMeet"
                    },
                },
            }
        event = service.events().insert(calendarId="primary", body=event, conferenceDataVersion=1).execute()
        output_str = f"Event {event_name} at {date_utc['start_datetime_utc']} created successfully, link for the event {event.get('htmlLink')}"
        return output_str

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **7** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Any, Type`
- `from pydantic import BaseModel, Field`
- `from superagi.tools.base_tool import BaseTool`
- `from sqlalchemy.orm import sessionmaker`
- `from superagi.models.db import connect_db`
- `from superagi.helper.google_calendar_creds import GoogleCalendarCreds`
- `from superagi.helper.calendar_date import CalendarDate`

### Classes

#### `CreateEventCalendarInput` (line 9)

No docstring

#### `CreateEventCalendarTool` (line 19)

No docstring

### Functions

#### `_execute(self, event_name: str, description: str, attendees: list, start_date: str = 'None', start_time: str = 'None', end_date: str = 'None', end_time: str = 'None', location: str = 'None')` (line 24)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.google_calendar.create_calendar_event import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/db.py](../superagi_models_db.py_docs.md)
- [superagi/helper/google_calendar_creds.py](../superagi_helper_google_calendar_creds.py_docs.md)
- [superagi/helper/calendar_date.py](../superagi_helper_calendar_date.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.251214Z
