# superagi/controllers/twitter_oauth.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/twitter_oauth.py`
- **Type**: .py
- **Size**: 3,504 bytes
- **Lines**: 72
- **Words**: ~219
- **Last Modified**: See git history

---

## Original Source Code

```python
import http.client as http_client
import json

from fastapi import APIRouter
from fastapi import Depends, Query
from fastapi.responses import RedirectResponse
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db

import superagi
from superagi.helper.auth import get_current_user, check_auth
from superagi.helper.twitter_tokens import TwitterTokens
from superagi.models.oauth_tokens import OauthTokens
from superagi.models.tool_config import ToolConfig
from superagi.models.toolkit import Toolkit
from superagi.helper.encyption_helper import decrypt_data, is_encrypted

router = APIRouter()

@router.get('/oauth-tokens')
async def twitter_oauth(oauth_token: str = Query(...),oauth_verifier: str = Query(...), Authorize: AuthJWT = Depends()):
    token_uri = f'https://api.twitter.com/oauth/access_token?oauth_verifier={oauth_verifier}&oauth_token={oauth_token}'
    conn = http_client.HTTPSConnection("api.twitter.com")
    conn.request("POST", token_uri, "")
    res = conn.getresponse()
    response_data = res.read().decode('utf-8')
    frontend_url = superagi.config.config.get_config("FRONTEND_URL", "http://localhost:3000")
    redirect_url_success = f"{frontend_url}/twitter_creds/?{response_data}"
    return RedirectResponse(url=redirect_url_success)

@router.post("/send_twitter_creds/{twitter_creds}")
def send_twitter_tool_configs(twitter_creds: str, Authorize: AuthJWT = Depends(check_auth)):
    current_user = get_current_user(Authorize)
    user_id = current_user.id
    credentials = json.loads(twitter_creds)
    credentials["user_id"] = user_id
    toolkit = db.session.query(Toolkit).filter(Toolkit.id == credentials["toolkit_id"]).first()
    api_key = db.session.query(ToolConfig).filter(ToolConfig.key == "TWITTER_API_KEY", ToolConfig.toolkit_id == credentials["toolkit_id"]).first()
    if is_encrypted(api_key.value):
        api_key.value = decrypt_data(api_key.value)
    api_key_secret = db.session.query(ToolConfig).filter(ToolConfig.key == "TWITTER_API_SECRET", ToolConfig.toolkit_id == credentials["toolkit_id"]).first()
    if is_encrypted(api_key_secret.value):
        api_key_secret.value = decrypt_data(api_key_secret.value)

    final_creds = {
        "api_key": api_key.value,
        "api_key_secret": api_key_secret.value,
        "oauth_token": credentials["oauth_token"],
        "oauth_token_secret": credentials["oauth_token_secret"]
    }
    tokens = OauthTokens().add_or_update(db.session, credentials["toolkit_id"], user_id, toolkit.organisation_id, "TWITTER_OAUTH_TOKENS", str(final_creds))
    if tokens:
        success = True
    else:
        success = False
    return success

@router.get("/get_twitter_creds/toolkit_id/{toolkit_id}")
def get_twitter_tool_configs(toolkit_id: int):
    twitter_config_key = db.session.query(ToolConfig).filter(ToolConfig.toolkit_id == toolkit_id,ToolConfig.key == "TWITTER_API_KEY").first()
    twitter_config_secret = db.session.query(ToolConfig).filter(ToolConfig.toolkit_id == toolkit_id,ToolConfig.key == "TWITTER_API_SECRET").first()
    if is_encrypted(twitter_config_key.value):
        twitter_config_key.value = decrypt_data(twitter_config_key.value)
    if is_encrypted(twitter_config_secret.value):
        twitter_config_secret.value = decrypt_data(twitter_config_secret.value)
    api_data =  {
        "api_key": twitter_config_key.value,
        "api_secret": twitter_config_secret.value
    }
    response = TwitterTokens(db.session).get_request_token(api_data)
    return response

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import http.client as http_client
import json

from fastapi import APIRouter
from fastapi import Depends, Query
from fastapi.responses import RedirectResponse
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db

import superagi
from superagi.helper.auth import get_current_user, check_auth
from superagi.helper.twitter_tokens import TwitterTokens
from superagi.models.oauth_tokens import OauthTokens
from superagi.models.tool_config import ToolConfig
from superagi.models.toolkit import Toolkit
from superagi.helper.encyption_helper import decrypt_data, is_encrypted

router`

### Functions

#### `twitter_oauth(oauth_token: str = Query(...)` (line 21)

No docstring

#### `send_twitter_tool_configs(twitter_creds: str, Authorize: AuthJWT = Depends(check_auth)` (line 32)

No docstring

#### `get_twitter_tool_configs(toolkit_id: int)` (line 59)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.twitter_oauth import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/helper/twitter_tokens.py](../superagi_helper_twitter_tokens.py_docs.md)
- [superagi/helper/encyption_helper.py](../superagi_helper_encyption_helper.py_docs.md)
- [superagi/models/tool_config.py](../superagi_models_tool_config.py_docs.md)
- [superagi/models/oauth_tokens.py](../superagi_models_oauth_tokens.py_docs.md)
- [superagi/models/toolkit.py](../superagi_models_toolkit.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.493487Z
