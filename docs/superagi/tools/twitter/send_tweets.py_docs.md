# superagi/tools/twitter/send_tweets.py - Documentation

## File Metadata
- **Path**: `superagi/tools/twitter/send_tweets.py`
- **Type**: .py
- **Size**: 1,771 bytes
- **Lines**: 40
- **Words**: ~171
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import BaseModel, Field

from superagi.helper.twitter_helper import TwitterHelper
from superagi.helper.twitter_tokens import TwitterTokens
from superagi.tools.base_tool import BaseTool


class SendTweetsInput(BaseModel):
    tweet_text: str = Field(...,
                            description="Tweet text to be posted from twitter handle, if no value is given keep the default value as 'None'")
    is_media: bool = Field(..., description="'True' if there is any media to be posted with Tweet else 'False'.")
    media_files: list = Field(..., description="Name of the media files to be uploaded.")


class SendTweetsTool(BaseTool):
    name: str = "Send Tweets Tool"
    args_schema: Type[BaseModel] = SendTweetsInput
    description: str = "Send and Schedule Tweets for your Twitter Handle"
    agent_id: int = None
    agent_execution_id: int = None

    def _execute(self, is_media: bool, tweet_text: str = 'None', media_files: list = []):
        toolkit_id = self.toolkit_config.toolkit_id
        session = self.toolkit_config.session
        creds = TwitterTokens(session).get_twitter_creds(toolkit_id)
        params = {}
        if is_media:
            media_ids = TwitterHelper().get_media_ids(session, media_files, creds, self.agent_id,
                                                      self.agent_execution_id)
            params["media"] = {"media_ids": media_ids}
        if tweet_text is not None:
            params["text"] = tweet_text
        tweet_response = TwitterHelper().send_tweets(params, creds)
        if tweet_response.status_code == 201:
            return "Tweet posted successfully!!"
        else:
            return "Error posting tweet. (Status code: {})".format(tweet_response.status_code)

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type`
- `from pydantic import BaseModel, Field`
- `from superagi.helper.twitter_helper import TwitterHelper`
- `from superagi.helper.twitter_tokens import TwitterTokens`
- `from superagi.tools.base_tool import BaseTool`

### Classes

#### `SendTweetsInput` (line 10)

No docstring

#### `SendTweetsTool` (line 17)

No docstring

### Functions

#### `_execute(self, is_media: bool, tweet_text: str = 'None', media_files: list = [])` (line 24)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.twitter.send_tweets import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/twitter_tokens.py](../superagi_helper_twitter_tokens.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/helper/twitter_helper.py](../superagi_helper_twitter_helper.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.135638Z
