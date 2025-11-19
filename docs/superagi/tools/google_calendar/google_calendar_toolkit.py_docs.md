# superagi/tools/google_calendar/google_calendar_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/google_calendar/google_calendar_toolkit.py`
- **Type**: .py
- **Size**: 1,236 bytes
- **Lines**: 22
- **Words**: ~87
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from superagi.tools.base_tool import BaseToolkit, BaseTool, ToolConfiguration
from typing import Type, List
from superagi.tools.google_calendar.create_calendar_event import CreateEventCalendarTool
from superagi.tools.google_calendar.delete_calendar_event import DeleteCalendarEventTool
from superagi.tools.google_calendar.list_calendar_events import ListCalendarEventsTool
from superagi.tools.google_calendar.event_details_calendar import EventDetailsCalendarTool
from superagi.types.key_type import ToolConfigKeyType

class GoogleCalendarToolKit(BaseToolkit, ABC):
    name: str = "Google Calendar Toolkit"
    description: str = "Google Calendar Tool kit contains all tools related to Google Calendar"

    def get_tools(self) -> List[BaseTool]:
        return [CreateEventCalendarTool(), DeleteCalendarEventTool(), ListCalendarEventsTool(), EventDetailsCalendarTool()]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="GOOGLE_CLIENT_ID", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret = False),
            ToolConfiguration(key="GOOGLE_CLIENT_SECRET", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret= True)
        ]
    
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **8** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import ABC`
- `from superagi.tools.base_tool import BaseToolkit, BaseTool, ToolConfiguration`
- `from typing import Type, List`
- `from superagi.tools.google_calendar.create_calendar_event import CreateEventCalendarTool`
- `from superagi.tools.google_calendar.delete_calendar_event import DeleteCalendarEventTool`
- `from superagi.tools.google_calendar.list_calendar_events import ListCalendarEventsTool`
- `from superagi.tools.google_calendar.event_details_calendar import EventDetailsCalendarTool`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `GoogleCalendarToolKit` (line 10)

No docstring

### Functions

#### `get_tools(self)` (line 14)

No docstring

#### `get_env_keys(self)` (line 17)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.google_calendar.google_calendar_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/google_calendar/delete_calendar_event.py](../superagi_tools_google_calendar_delete_calendar_event.py_docs.md)
- [superagi/tools/google_calendar/event_details_calendar.py](../superagi_tools_google_calendar_event_details_calendar.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/google_calendar/list_calendar_events.py](../superagi_tools_google_calendar_list_calendar_events.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/tools/google_calendar/create_calendar_event.py](../superagi_tools_google_calendar_create_calendar_event.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.246324Z
