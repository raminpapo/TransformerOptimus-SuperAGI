# superagi/tools/email/email_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/email/email_toolkit.py`
- **Type**: .py
- **Size**: 1,733 bytes
- **Lines**: 27
- **Words**: ~102
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from superagi.tools.base_tool import BaseToolkit, BaseTool, ToolConfiguration
from typing import Type, List
from superagi.tools.email.read_email import ReadEmailTool
from superagi.tools.email.send_email import SendEmailTool
from superagi.tools.email.send_email_attachment import SendEmailAttachmentTool
from superagi.types.key_type import ToolConfigKeyType


class EmailToolkit(BaseToolkit, ABC):
    name: str = "Email Toolkit"
    description: str = "Email Tool kit contains all tools related to sending email"

    def get_tools(self) -> List[BaseTool]:
        return [ReadEmailTool(), SendEmailTool(), SendEmailAttachmentTool()]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="EMAIL_ADDRESS", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret = False),
            ToolConfiguration(key="EMAIL_PASSWORD", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=True),
            ToolConfiguration(key="EMAIL_SIGNATURE", key_type=ToolConfigKeyType.STRING, is_required=False, is_secret=False),
            ToolConfiguration(key="EMAIL_DRAFT_MODE", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False),
            ToolConfiguration(key="EMAIL_DRAFT_FOLDER", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False),
            ToolConfiguration(key="EMAIL_SMTP_HOST", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False),
            ToolConfiguration(key="EMAIL_SMTP_PORT", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False),
            ToolConfiguration(key="EMAIL_IMAP_SERVER", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False)
        ]
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **7** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import ABC`
- `from superagi.tools.base_tool import BaseToolkit, BaseTool, ToolConfiguration`
- `from typing import Type, List`
- `from superagi.tools.email.read_email import ReadEmailTool`
- `from superagi.tools.email.send_email import SendEmailTool`
- `from superagi.tools.email.send_email_attachment import SendEmailAttachmentTool`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `EmailToolkit` (line 10)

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
from superagi.tools.email.email_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/email/send_email_attachment.py](../superagi_tools_email_send_email_attachment.py_docs.md)
- [superagi/tools/email/read_email.py](../superagi_tools_email_read_email.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/email/send_email.py](../superagi_tools_email_send_email.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.174925Z
