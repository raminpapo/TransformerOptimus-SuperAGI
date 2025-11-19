# superagi/llms/google_palm.py - Documentation

## File Metadata
- **Path**: `superagi/llms/google_palm.py`
- **Type**: .py
- **Size**: 3,433 bytes
- **Lines**: 107
- **Words**: ~301
- **Last Modified**: See git history

---

## Original Source Code

```python
import google.generativeai as palm

from superagi.config.config import get_config
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm


class GooglePalm(BaseLlm):
    def __init__(self, api_key, model='models/chat-bison-001', temperature=0.6, candidate_count=1, top_k=40,
                 top_p=0.95):
        """
        Args:
            api_key (str): The Google PALM API key.
            model (str): The model.
            temperature (float): The temperature.
            candidate_count (int): The number of candidates.
            top_k (int): The top k.
            top_p (float): The top p.
        """
        self.model = model
        self.temperature = temperature
        self.candidate_count = candidate_count
        self.top_k = top_k
        self.top_p = top_p
        self.api_key = api_key
        palm.configure(api_key=api_key)

    def get_source(self):
        return "google palm"

    def get_api_key(self):
        """
        Returns:
            str: The API key.
        """
        return self.api_key

    def get_model(self):
        """
        Returns:
            str: The model.
        """
        return self.model

    def chat_completion(self, messages, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT") or 800, examples=[], context=""):
        """
        Call the Google PALM chat API.

        Args:
            context (str): The context.
            examples (list): The examples.
            messages (list): The messages.

        Returns:
            dict: The response.
        """

        prompt = "\n".join(["`" + message["role"] + "`: " + message["content"] + "" for message in messages])
        # role does not yield right results in case of single step prompt
        if len(messages) == 1:
            prompt = messages[0]['content']
        try:
            # NOTE: Default chat based palm bison model has different issues. We will switch to it once it gets fixed.
            final_model = "models/text-bison-001" if self.model == "models/chat-bison-001" else self.model
            completion = palm.generate_text(
                model=final_model,
                temperature=self.temperature,
                candidate_count=self.candidate_count,
                top_k=self.top_k,
                top_p=self.top_p,
                prompt=prompt,
                max_output_tokens=int(max_tokens),
            )
            # print(completion.result)
            return {"response": completion, "content": completion.result}
        except Exception as exception:
            logger.info("Google palm Exception:", exception)
            return {"error": "ERROR_GOOGLE_PALM", "message": "Google palm exception"}

    def verify_access_key(self):
        """
        Verify the access key is valid.

        Returns:
            bool: True if the access key is valid, False otherwise.
        """
        try:
            models = palm.list_models()
            return True
        except Exception as exception:
            logger.info("Google palm Exception:", exception)
            return False

    def get_models(self):
        """
        Get the models.

        Returns:
            list: The models.
        """
        try:
            models_supported = ["chat-bison-001"]
            return models_supported
        except Exception as exception:
            logger.info("Google palm Exception:", exception)
            return []

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **7** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import google.generativeai as palm

from superagi.config.config import get_config
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm


class GooglePalm`

### Classes

#### `GooglePalm` (line 8)

No docstring

### Functions

#### `__init__(self, api_key, model='models/chat-bison-001', temperature=0.6, candidate_count=1, top_k=40,
                 top_p=0.95)` (line 9)

Args:
            api_key (str): The Google PALM API key.
            model (str): The model.
            temperature (float): The temperature.
            candidate_count (int): The number of candida

#### `get_source(self)` (line 28)

No docstring

#### `get_api_key(self)` (line 31)

Returns:
            str: The API key.

#### `get_model(self)` (line 38)

Returns:
            str: The model.

#### `chat_completion(self, messages, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT")` (line 45)

Call the Google PALM chat API.

        Args:
            context (str): The context.
            examples (list): The examples.
            messages (list): The messages.

        Returns:
          

#### `verify_access_key(self)` (line 80)

Verify the access key is valid.

        Returns:
            bool: True if the access key is valid, False otherwise.

#### `get_models(self)` (line 94)

Get the models.

        Returns:
            list: The models.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.llms.google_palm import ClassName, function_name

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
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.438038Z
