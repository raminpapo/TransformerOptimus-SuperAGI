# superagi/llms/hugging_face.py - Documentation

## File Metadata
- **Path**: `superagi/llms/hugging_face.py`
- **Type**: .py
- **Size**: 3,708 bytes
- **Lines**: 111
- **Words**: ~308
- **Last Modified**: See git history

---

## Original Source Code

```python
import os
import requests
import json
from superagi.config.config import get_config
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm
from superagi.llms.utils.huggingface_utils.tasks import Tasks, TaskParameters
from superagi.llms.utils.huggingface_utils.public_endpoints import ACCOUNT_VERIFICATION_URL

class HuggingFace(BaseLlm):
    def __init__(
        self,
        api_key,
        model = None ,
        end_point = None,
        task=Tasks.TEXT_GENERATION,
        **kwargs
    ):
        self.api_key = api_key
        self.model = model
        self.end_point = end_point
        self.task = task
        self.task_params = TaskParameters().get_params(self.task, **kwargs)
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def get_source(self):
            return "hugging face"

    def get_api_key(self):
        """
        Returns:
            str: The API key.
        """
        return self.api_key

    def get_model(self):
        """
        The API needs a POST request with the parameter "inputs".

        Returns:
            response from the endpoint
        """

        return self.model

    def get_models(self):
        """
        Returns:
            str: The model.
        """
        return self.model

    def verify_access_key(self):
        """
        Verify the access key is valid.

        Returns:
            bool: True if the access key is valid, False otherwise.
        """
        response = requests.get(ACCOUNT_VERIFICATION_URL, headers=self.headers)

        # A more sophisticated check could be done here.
        # Ideally we should be checking the response from the endpoint along with the status code.
        # If the desired response is not received, we should return False and log the response.
        return response.status_code == 200

    def chat_completion(self, messages, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT")):
        """
        Call the HuggingFace inference API.
        Args:
            messages (list): The messages.
            max_tokens (int): The maximum number of tokens.
        Returns:
            dict: The response.
        """
        try:
            if isinstance(messages, list):
                messages = messages[0]["content"] + "\nThe response in json schema:"
            params = self.task_params
            if self.task == Tasks.TEXT_GENERATION:
                params["max_new_tokens"] = max_tokens
            params['return_full_text'] = False
            payload = {
                "inputs": messages,
                "parameters": self.task_params,
                "options": {
                    "use_cache": False,
                    "wait_for_model": True,
                }
            }
            response = requests.post(self.end_point, headers=self.headers, data=json.dumps(payload))
            completion = json.loads(response.content.decode("utf-8"))
            logger.info(f"{completion=}")
            if self.task == Tasks.TEXT_GENERATION:
                content = completion[0]["generated_text"]
            else:
                content = completion[0]["answer"]

            return {"response": completion, "content": content}
        except Exception as exception:
            logger.error(f"HF Exception: {exception}")
            return {"error": "ERROR_HUGGINGFACE", "message": "HuggingFace Inference exception", "details": exception}

    def verify_end_point(self):
        data = json.dumps({"inputs": "validating end_point"})
        response = requests.post(self.end_point, headers=self.headers, data=data)

        return response.json()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **8** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import os
import requests
import json
from superagi.config.config import get_config
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm
from superagi.llms.utils.huggingface_utils.tasks import Tasks, TaskParameters
from superagi.llms.utils.huggingface_utils.public_endpoints import ACCOUNT_VERIFICATION_URL

class HuggingFace`

### Classes

#### `HuggingFace` (line 10)

No docstring

### Functions

#### `__init__(self,
        api_key,
        model = None ,
        end_point = None,
        task=Tasks.TEXT_GENERATION,
        **kwargs)` (line 11)

No docstring

#### `get_source(self)` (line 29)

No docstring

#### `get_api_key(self)` (line 32)

Returns:
            str: The API key.

#### `get_model(self)` (line 39)

The API needs a POST request with the parameter "inputs".

        Returns:
            response from the endpoint

#### `get_models(self)` (line 49)

Returns:
            str: The model.

#### `verify_access_key(self)` (line 56)

Verify the access key is valid.

        Returns:
            bool: True if the access key is valid, False otherwise.

#### `chat_completion(self, messages, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT")` (line 70)

Call the HuggingFace inference API.
        Args:
            messages (list): The messages.
            max_tokens (int): The maximum number of tokens.
        Returns:
            dict: The response

#### `verify_end_point(self)` (line 107)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.llms.hugging_face import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/llms/utils/huggingface_utils/tasks.py](../superagi_llms_utils_huggingface_utils_tasks.py_docs.md)
- [superagi/llms/utils/huggingface_utils/public_endpoints.py](../superagi_llms_utils_huggingface_utils_public_endpoints.py_docs.md)
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.432556Z
