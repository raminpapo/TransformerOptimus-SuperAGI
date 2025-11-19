# superagi/tools/google_calendar/delete_calendar_event.py - Documentation

## File Metadata
- **Path**: `superagi/tools/google_calendar/delete_calendar_event.py`
- **Type**: .py
- **Size**: 1,528 bytes
- **Lines**: 38
- **Words**: ~149
- **Last Modified**: See git history

---

## Original Source Code

```python
import base64
from typing import Any, Type
from pydantic import BaseModel, Field
from superagi.tools.base_tool import BaseTool
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from superagi.helper.google_calendar_creds import GoogleCalendarCreds

class DeleteCalendarEventInput(BaseModel):
    event_id: str = Field(..., description="The id of event to be deleted from Google Calendar. default value is None")

class DeleteCalendarEventTool(BaseTool):
    name: str = "Delete Google Calendar Event"
    args_schema: Type[BaseModel] = DeleteCalendarEventInput
    description: str = "Delete an event from Google Calendar"



    def _execute(self, event_id: str):
        service = GoogleCalendarCreds(self.toolkit_config.session).get_credentials(self.toolkit_config.toolkit_id)
        if service["success"]:
            service = service["service"]
        else:
            return f"Kindly connect to Google Calendar"
        if event_id == "None":
            return f"Add Event ID to delete an event from Google Calendar"
        else:
            if len(event_id) % 4 != 0:  
                event_id += "=" * (4 - (len(event_id) % 4))  
            decoded_id = base64.b64decode(event_id)
            eid = decoded_id.decode("utf-8")
            eid  = eid.split(" ", 1)[0]
            result = service.events().delete(
                calendarId = "primary",
                eventId = eid
            ).execute()
            return f"Event Successfully deleted from your Google Calendar"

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
from superagi.tools.base_tool import BaseTool
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from superagi.helper.google_calendar_creds import GoogleCalendarCreds

class DeleteCalendarEventInput`

### Classes

#### `DeleteCalendarEventInput` (line 9)

No docstring

#### `DeleteCalendarEventTool` (line 12)

No docstring

### Functions

#### `_execute(self, event_id: str)` (line 19)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.google_calendar.delete_calendar_event import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.253043Z
