# tests/unit_tests/tools/email/test_send_email.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/email/test_send_email.py`
- **Type**: .py
- **Size**: 2,158 bytes
- **Lines**: 64
- **Words**: ~134
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch, MagicMock

from superagi.tools.email.send_email import SendEmailTool


def mock_get_tool_config(key):
    configs = {
        'EMAIL_ADDRESS': 'sender@example.com',
        'EMAIL_PASSWORD': 'password',
        'EMAIL_SIGNATURE': '',
        'EMAIL_DRAFT_MODE': 'False',
        'EMAIL_DRAFT_FOLDER': 'Drafts',
        'EMAIL_IMAP_SERVER': 'imap.example.com',
        'EMAIL_SMTP_HOST': 'host',
        'EMAIL_SMTP_PORT': 'port',
    }
    return configs.get(key)

def mock_get_draft_tool_config(key):
    configs = {
        'EMAIL_ADDRESS': 'sender@example.com',
        'EMAIL_PASSWORD': 'password',
        'EMAIL_SIGNATURE': '',
        'EMAIL_DRAFT_MODE': 'True',
        'EMAIL_DRAFT_FOLDER': 'Drafts',
        'EMAIL_IMAP_SERVER': 'imap.example.com',
        'EMAIL_SMTP_HOST': 'host',
        'EMAIL_SMTP_PORT': 'port',
    }
    return configs.get(key)


@patch('smtplib.SMTP')
@patch('superagi.helper.imap_email.ImapEmail.imap_open')
def test_execute_sends_email(mock_imap_open, mock_smtp):
    # Given
    send_email_tool = SendEmailTool()
    mock_resp = MagicMock()
    mock_resp.raise_for_status.return_value = None
    mock_resp.json.return_value = 'data'

    send_email_tool.toolkit_config.get_tool_config = mock_get_tool_config

    # When
    result = send_email_tool._execute('receiver@example.com', 'test subject', 'test body')

    # Then
    assert result == 'Email was sent to receiver@example.com'
    mock_smtp.assert_called_once_with('host', 'port')


@patch('smtplib.SMTP')
@patch('superagi.helper.imap_email.ImapEmail.imap_open')
def test_execute_sends_email_to_draft(mock_imap_open, mock_smtp):
    send_email_tool = SendEmailTool()
    send_email_tool.toolkit_config.get_tool_config = mock_get_draft_tool_config

    result = send_email_tool._execute('receiver@example.com', 'test subject', 'test body')

    assert result == 'Email went to Drafts'
    mock_imap_open.assert_called_once_with('Drafts', 'sender@example.com', 'password', 'imap.example.com')
    mock_imap_instance = mock_imap_open.return_value
    mock_imap_instance.append.assert_called_once()
    mock_smtp.assert_not_called()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **4** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch, MagicMock`
- `from superagi.tools.email.send_email import SendEmailTool`

### Functions

#### `mock_get_tool_config(key)` (line 6)

No docstring

#### `mock_get_draft_tool_config(key)` (line 19)

No docstring

#### `test_execute_sends_email(mock_imap_open, mock_smtp)` (line 35)

No docstring

#### `test_execute_sends_email_to_draft(mock_imap_open, mock_smtp)` (line 54)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.email.test_send_email import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/email/send_email.py](../superagi_tools_email_send_email.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.709379Z
