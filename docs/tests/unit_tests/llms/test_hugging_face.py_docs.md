# tests/unit_tests/llms/test_hugging_face.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/llms/test_hugging_face.py`
- **Type**: .py
- **Size**: 3,008 bytes
- **Lines**: 77
- **Words**: ~250
- **Last Modified**: See git history

---

## Original Source Code

```python
import os
from unittest.mock import patch, Mock
from unittest import TestCase
import requests
import json
from superagi.llms.hugging_face import HuggingFace
from superagi.config.config import get_config
from superagi.llms.utils.huggingface_utils.tasks import Tasks, TaskParameters
from superagi.llms.utils.huggingface_utils.public_endpoints import ACCOUNT_VERIFICATION_URL


class TestHuggingFace(TestCase):

#     @patch.object(requests, "post")
#     def test_chat_completion(self, mock_post):
#         # Arrange
#         api_key = 'test_api_key'
#         model = 'test_model'
#         end_point = 'test_end_point'
#         hf_instance = HuggingFace(api_key, model=model, end_point=end_point)
#         messages = [{"role": "system", "content": "You are a helpful assistant."}]
#         mock_post.return_value = Mock()
#         mock_post.return_value.content = b'{"0": {"generated_text": "Sure, I can help with that."}}'
#
#         # Act
#         result = hf_instance.chat_completion(messages)
#
#         # Assert
#         mock_post.assert_called_with(
#             end_point,
#             headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
#             data=json.dumps({
#                 "inputs": "You are a helpful assistant.\nThe responses in json schema:",
#                 "parameters": TaskParameters().get_params(Tasks.TEXT_GENERATION),
#                 "options": {
#                     "use_cache": False,
#                     "wait_for_model": True,
#                 }
#             })
#         )
#         assert result == {"response": {0: {"generated_text": "Sure, I can help with that."}}, "content": "Sure, I can help with that."}

    @patch.object(requests, "get")
    def test_verify_access_key(self, mock_get):
        # Arrange
        api_key = 'test_api_key'
        model = 'test_model'
        end_point = 'test_end_point'
        hf_instance = HuggingFace(api_key, model=model, end_point=end_point)
        mock_get.return_value.status_code = 200

        # Act
        result = hf_instance.verify_access_key()

        # Assert
        mock_get.assert_called_with(ACCOUNT_VERIFICATION_URL, headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
        assert result is True

    @patch.object(requests, "post")
    def test_verify_end_point(self, mock_post):
        # Arrange
        api_key = 'test_api_key'
        model = 'test_model'
        end_point = 'test_end_point'
        hf_instance = HuggingFace(api_key, model=model, end_point=end_point)
        mock_post.return_value.json.return_value = {"valid_response": "valid"}

        # Act
        result = hf_instance.verify_end_point()

        # Assert
        mock_post.assert_called_with(
            end_point,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            data=json.dumps({"inputs": "validating end_point"})
        )
        assert result == {"valid_response": "valid"}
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

- `import os
from unittest.mock import patch, Mock
from unittest import TestCase
import requests
import json
from superagi.llms.hugging_face import HuggingFace
from superagi.config.config import get_config
from superagi.llms.utils.huggingface_utils.tasks import Tasks, TaskParameters
from superagi.llms.utils.huggingface_utils.public_endpoints import ACCOUNT_VERIFICATION_URL


class TestHuggingFace`

### Classes

#### `TestHuggingFace` (line 12)

No docstring

### Functions

#### `test_chat_completion(self, mock_post)` (line 15)

No docstring

#### `test_verify_access_key(self, mock_get)` (line 44)

No docstring

#### `test_verify_end_point(self, mock_post)` (line 60)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.llms.test_hugging_face import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/llms/utils/huggingface_utils/public_endpoints.py](../superagi_llms_utils_huggingface_utils_public_endpoints.py_docs.md)
- [superagi/llms/hugging_face.py](../superagi_llms_hugging_face.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/llms/utils/huggingface_utils/tasks.py](../superagi_llms_utils_huggingface_utils_tasks.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.813202Z
