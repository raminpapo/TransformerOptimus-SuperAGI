# tests/unit_tests/tools/twitter/test_send_tweets.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/twitter/test_send_tweets.py`
- **Type**: .py
- **Size**: 2,467 bytes
- **Lines**: 51
- **Words**: ~165
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from unittest.mock import MagicMock, patch
from superagi.tools.twitter.send_tweets import SendTweetsInput, SendTweetsTool


class TestSendTweetsInput(unittest.TestCase):
    def test_fields(self):
        # Creating object
        data = SendTweetsInput(tweet_text='Hello world', is_media=True, media_files=['image1.png', 'image2.png'])
        # Testing object
        self.assertEqual(data.tweet_text, 'Hello world')
        self.assertEqual(data.is_media, True)
        self.assertEqual(data.media_files, ['image1.png', 'image2.png'])


class TestSendTweetsTool(unittest.TestCase):
    @patch('superagi.helper.twitter_tokens.TwitterTokens.get_twitter_creds', return_value={'token': '123', 'token_secret': '456'})
    @patch('superagi.helper.twitter_helper.TwitterHelper.get_media_ids', return_value=[789])
    @patch('superagi.helper.twitter_helper.TwitterHelper.send_tweets')
    def test_execute(self, mock_send_tweets, mock_get_media_ids, mock_get_twitter_creds):
        # Mock the response from 'send_tweets'
        responseMock = MagicMock()
        responseMock.status_code = 201
        mock_send_tweets.return_value = responseMock

        # Creating SendTweetsTool object
        obj = SendTweetsTool()
        obj.toolkit_config = MagicMock()
        obj.toolkit_config.toolkit_id = 1
        obj.toolkit_config.session = MagicMock()
        obj.agent_id = 99
        obj.agent_execution_id = 1

        # Testing when 'is_media' is True, 'tweet_text' is 'None' and 'media_files' is an empty list
        self.assertEqual(obj._execute(True), "Tweet posted successfully!!")
        mock_get_twitter_creds.assert_called_once_with(1)
        mock_send_tweets.assert_called_once_with({'media': {'media_ids': [789]}, 'text': 'None'}, {'token': '123', 'token_secret': '456'})

        # Testing when 'is_media' is False, 'tweet_text' is 'Hello world' and 'media_files' is a list with elements
        mock_get_twitter_creds.reset_mock()
        mock_get_media_ids.reset_mock()
        mock_send_tweets.reset_mock()
        responseMock.status_code = 400
        self.assertEqual(obj._execute(False, 'Hello world', ['image1.png']), "Error posting tweet. (Status code: 400)")
        mock_get_twitter_creds.assert_called_once_with(1)
        mock_get_media_ids.assert_not_called()
        mock_send_tweets.assert_called_once_with({'text': 'Hello world'}, {'token': '123', 'token_secret': '456'})


if __name__ == '__main__':
    unittest.main()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from unittest.mock import MagicMock, patch
from superagi.tools.twitter.send_tweets import SendTweetsInput, SendTweetsTool


class TestSendTweetsInput`

### Classes

#### `TestSendTweetsInput` (line 6)

No docstring

#### `TestSendTweetsTool` (line 16)

No docstring

### Functions

#### `test_fields(self)` (line 7)

No docstring

#### `test_execute(self, mock_send_tweets, mock_get_media_ids, mock_get_twitter_creds)` (line 20)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.twitter.test_send_tweets import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/twitter/send_tweets.py](../superagi_tools_twitter_send_tweets.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.699365Z
