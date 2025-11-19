# superagi/helper/imap_email.py - Documentation

## File Metadata
- **Path**: `superagi/helper/imap_email.py`
- **Type**: .py
- **Size**: 1,259 bytes
- **Lines**: 40
- **Words**: ~121
- **Last Modified**: See git history

---

## Original Source Code

```python
import imaplib


class ImapEmail:

    def imap_open(self, imap_folder, email_sender, email_password, imap_server) -> imaplib.IMAP4_SSL:
        """
        Function to open an IMAP connection to the email server.

        Args:
            imap_folder (str): The folder to open.
            email_sender (str): The email address of the sender.
            email_password (str): The password of the sender.

        Returns:
            imaplib.IMAP4_SSL: The IMAP connection.
        """
        conn = imaplib.IMAP4_SSL(imap_server)
        conn.login(email_sender, email_password)
        conn.select(imap_folder)
        return conn

    def adjust_imap_folder(self, imap_folder, email_sender) -> str:
        """
        Function to adjust the IMAP folder based on the email address of the sender.

        Args:
            imap_folder (str): The folder to open.
            email_sender (str): The email address of the sender.

        Returns:
            str: The adjusted IMAP folder.
        """
        if "@gmail" in email_sender.lower():
            if "sent" in imap_folder.lower():
                return '"[Gmail]/Sent Mail"'
            if "draft" in imap_folder.lower():
                return '"[Gmail]/Drafts"'
        return imap_folder

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import imaplib


class ImapEmail`

### Classes

#### `ImapEmail` (line 4)

No docstring

### Functions

#### `imap_open(self, imap_folder, email_sender, email_password, imap_server)` (line 6)

Function to open an IMAP connection to the email server.

        Args:
            imap_folder (str): The folder to open.
            email_sender (str): The email address of the sender.
            

#### `adjust_imap_folder(self, imap_folder, email_sender)` (line 23)

Function to adjust the IMAP folder based on the email address of the sender.

        Args:
            imap_folder (str): The folder to open.
            email_sender (str): The email address of the 

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.imap_email import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.316888Z
