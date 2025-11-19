# superagi/tools/google_calendar/event_details_calendar.py - Documentation

## File Metadata
- **Path**: `superagi/tools/google_calendar/event_details_calendar.py`
- **Type**: .py
- **Size**: 2,172 bytes
- **Lines**: 46
- **Words**: ~209
- **Last Modified**: See git history

---

## Original Source Code

```python
import base64
from typing import Any, Type
from pydantic import BaseModel, Field
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from superagi.tools.base_tool import BaseTool
from superagi.helper.google_calendar_creds import GoogleCalendarCreds

class EventDetailsCalendarInput(BaseModel):
    event_id: str = Field(..., description="The id of event to be fetched from Google Calendar. if no value is given keep default value is None")

class EventDetailsCalendarTool(BaseTool):
    name: str = "Fetch Google Calendar Event"
    args_schema: Type[BaseModel] = EventDetailsCalendarInput
    description: str = "Fetch an event from Google Calendar"

    def _execute(self, event_id: str):
        service = GoogleCalendarCreds(self.toolkit_config.session).get_credentials(self.toolkit_config.toolkit_id)
        if service["success"]:
            service = service["service"]
        else:
            return f"Kindly connect to Google Calendar"
        if event_id == "None":
            return f"Add Event ID to fetch details of an event from Google Calendar"
        else:
            if len(event_id) % 4 != 0:  
                event_id += "=" * (4 - (len(event_id) % 4))  
            decoded_id = base64.b64decode(event_id)
            eid = decoded_id.decode("utf-8")
            eid  = eid.split(" ", 1)[0]
            result = service.events().get(
                calendarId = "primary",
                eventId = eid
            ).execute()
            if "summary" in result:
                summary = result['summary']
            if result['start'] and result['end']:
                start_date = result['start']['dateTime']
                end_date = result['end']['dateTime']
            attendees = []
            if "attendees" in result:
                for attendee in result['attendees']:
                    attendees.append(attendee['email'])
            attendees_str = ','.join(attendees)
            output_str = f"Event details for the event id '{event_id}' is - \nSummary : {summary}\nStart Date and Time : {start_date}\nEnd Date and Time : {end_date}\nAttendees : {attendees_str}"
            return output_str
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import base64
from typing import Any, Type
from pydantic import BaseModel, Field
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from superagi.tools.base_tool import BaseTool
from superagi.helper.google_calendar_creds import GoogleCalendarCreds

class EventDetailsCalendarInput`

### Classes

#### `EventDetailsCalendarInput` (line 9)

No docstring

#### `EventDetailsCalendarTool` (line 12)

No docstring

### Functions

#### `_execute(self, event_id: str)` (line 17)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.google_calendar.event_details_calendar import ClassName, function_name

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
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.257300Z
