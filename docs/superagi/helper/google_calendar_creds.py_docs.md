# superagi/helper/google_calendar_creds.py - Documentation

## File Metadata
- **Path**: `superagi/helper/google_calendar_creds.py`
- **Type**: .py
- **Size**: 3,405 bytes
- **Lines**: 70
- **Words**: ~225
- **Last Modified**: See git history

---

## Original Source Code

```python
import pickle
import os
import json
import ast
from  datetime import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from google.auth.transport.requests import Request
from superagi.config.config import get_config
from googleapiclient.discovery import build
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from sqlalchemy.orm import Session
from superagi.models.tool_config import ToolConfig
from superagi.resource_manager.file_manager import FileManager
from superagi.models.toolkit import Toolkit
from superagi.models.oauth_tokens import OauthTokens
from superagi.helper.encyption_helper import decrypt_data, is_encrypted

class GoogleCalendarCreds:

    def __init__(self, session: Session):
        self.session = session

    def get_credentials(self, toolkit_id):
        toolkit = self.session.query(Toolkit).filter(Toolkit.id == toolkit_id).first()
        organisation_id = toolkit.organisation_id
        google_creds = self.session.query(OauthTokens).filter(OauthTokens.toolkit_id == toolkit_id, OauthTokens.organisation_id == organisation_id).first()
        if google_creds:
            user_id = google_creds.user_id
            final_creds = json.loads(google_creds.value)
            final_creds["refresh_token"] = self.fix_refresh_token(final_creds["refresh_token"])
            expire_time = datetime.strptime(final_creds["expiry"], "%Y-%m-%dT%H:%M:%S.%fZ")
            google_creds = self.session.query(ToolConfig).filter(ToolConfig.toolkit_id == toolkit_id).all()
            client_id = ""
            client_secret = ""
            for credentials in google_creds:
                credentials = credentials.__dict__
                if credentials["key"] == "GOOGLE_CLIENT_ID":
                    if is_encrypted(credentials["value"]):
                        client_id = decrypt_data(credentials["value"])
                    else:
                        client_id = credentials["value"]
                if credentials["key"] == "GOOGLE_CLIENT_SECRET":
                    if is_encrypted(credentials["value"]):
                        client_secret = decrypt_data(credentials["value"])
                    else:
                        client_secret = credentials["value"]
            creds = Credentials.from_authorized_user_info(info={
                "client_id": client_id,
                "client_secret": client_secret,
                "refresh_token": final_creds["refresh_token"],
                "scopes": "https://www.googleapis.com/auth/calendar"
            })
            if expire_time > datetime.utcnow():
                creds.refresh(Request())
                creds_json = creds.to_json()
                tokens = OauthTokens().add_or_update(self.session, toolkit_id, user_id, toolkit.organisation_id, "GOOGLE_CALENDAR_OAUTH_TOKENS", str(creds_json))
        else:
            return {"success": False}
        service = build('calendar','v3',credentials=creds)
        return {"success": True, "service": service}
    
    def fix_refresh_token(self, refresh_token):
        if refresh_token.count('/') == 1:
            # Find the position of '/'
            slash_index = refresh_token.index('/')
            # Insert one more '/' at the position
            refresh_token = refresh_token[:slash_index+1] + '/' + refresh_token[slash_index+1:]
        return refresh_token
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pickle
import os
import json
import ast
from  datetime import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from google.auth.transport.requests import Request
from superagi.config.config import get_config
from googleapiclient.discovery import build
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db
from sqlalchemy.orm import Session
from superagi.models.tool_config import ToolConfig
from superagi.resource_manager.file_manager import FileManager
from superagi.models.toolkit import Toolkit
from superagi.models.oauth_tokens import OauthTokens
from superagi.helper.encyption_helper import decrypt_data, is_encrypted

class GoogleCalendarCreds`

### Classes

#### `GoogleCalendarCreds` (line 20)

No docstring

### Functions

#### `__init__(self, session: Session)` (line 22)

No docstring

#### `get_credentials(self, toolkit_id)` (line 25)

No docstring

#### `fix_refresh_token(self, refresh_token)` (line 64)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.google_calendar_creds import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/helper/encyption_helper.py](../superagi_helper_encyption_helper.py_docs.md)
- [superagi/models/tool_config.py](../superagi_models_tool_config.py_docs.md)
- [superagi/models/oauth_tokens.py](../superagi_models_oauth_tokens.py_docs.md)
- [superagi/resource_manager/file_manager.py](../superagi_resource_manager_file_manager.py_docs.md)
- [superagi/models/db.py](../superagi_models_db.py_docs.md)
- [superagi/models/toolkit.py](../superagi_models_toolkit.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.341636Z
