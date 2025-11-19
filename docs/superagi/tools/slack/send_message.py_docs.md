# superagi/tools/slack/send_message.py - Documentation

## File Metadata
- **Path**: `superagi/tools/slack/send_message.py`
- **Type**: .py
- **Size**: 1,681 bytes
- **Lines**: 60
- **Words**: ~175
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import Field, BaseModel

from superagi.tools.base_tool import BaseTool
from superagi.config.config import get_config
from slack_sdk import WebClient


class SlackMessageSchema(BaseModel):
    channel: str = Field(
        ...,
        description="Slack Channel/Group Name"
    )
    message: str = Field(
        ...,
        description="Text Message to be sent to a person or a group or people"
    )


class SlackMessageTool(BaseTool):
    """
    Slack Message Tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

    This Tool works for both Individual and Group messages
    - Individual Texting - Provide user-id
    - Group Texting - Provide group-id
    """
    name = "SendSlackMessage"
    description = "Send text message in Slack"
    args_schema: Type[SlackMessageSchema] = SlackMessageSchema

    def _execute(self, channel: str, message: str):
        """
        Execute the Slack Message Tool.

        Args:
            channel : The channel name.
            message : The message to be sent.

        Returns:
            success message if message is sent successfully or failure message if message sending fails.
        """
        slack = self.build_slack_web_client()
        response = slack.chat_postMessage(channel=channel, text=message)

        if response['ok']:
            return f'Message sent to {channel} Successfully'
        else:
            return 'Message sending failed!'

    def build_slack_web_client(self):
        slack_bot_token = self.get_tool_config("SLACK_BOT_TOKEN")
        return WebClient(token=slack_bot_token)

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **2** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type`
- `from pydantic import Field, BaseModel`
- `from superagi.tools.base_tool import BaseTool`
- `from superagi.config.config import get_config`
- `from slack_sdk import WebClient`

### Classes

#### `SlackMessageSchema` (line 10)

No docstring

#### `SlackMessageTool` (line 21)

Slack Message Tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

    This Tool works for both Individual and Group messages
 

### Functions

#### `_execute(self, channel: str, message: str)` (line 38)

Execute the Slack Message Tool.

        Args:
            channel : The channel name.
            message : The message to be sent.

        Returns:
            success message if message is sent su

#### `build_slack_web_client(self)` (line 57)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.slack.send_message import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.195042Z
