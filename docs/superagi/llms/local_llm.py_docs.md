# superagi/llms/local_llm.py - Documentation

## File Metadata
- **Path**: `superagi/llms/local_llm.py`
- **Type**: .py
- **Size**: 3,234 bytes
- **Lines**: 92
- **Words**: ~242
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.config.config import get_config
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm
from superagi.helper.llm_loader import LLMLoader


class LocalLLM(BaseLlm):
    def __init__(self, temperature=0.6, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT"), top_p=1,
                 frequency_penalty=0,
                 presence_penalty=0, number_of_results=1, model=None, api_key='EMPTY', context_length=4096):
        """
        Args:
            model (str): The model.
            temperature (float): The temperature.
            max_tokens (int): The maximum number of tokens.
            top_p (float): The top p.
            frequency_penalty (float): The frequency penalty.
            presence_penalty (float): The presence penalty.
            number_of_results (int): The number of results.
        """
        self.model = model
        self.api_key = api_key
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.top_p = top_p
        self.frequency_penalty = frequency_penalty
        self.presence_penalty = presence_penalty
        self.number_of_results = number_of_results
        self.context_length = context_length

        llm_loader = LLMLoader(self.context_length)
        self.llm_model = llm_loader.model
        self.llm_grammar = llm_loader.grammar

    def chat_completion(self, messages, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT")):
        """
        Call the chat completion.

        Args:
            messages (list): The messages.
            max_tokens (int): The maximum number of tokens.

        Returns:
            dict: The response.
        """
        try:
            if self.llm_model is None or self.llm_grammar is None:
                logger.error("Model not found.")
                return {"error": "Model loading error", "message": "Model not found. Please check your model path and try again."}
            else:
                response = self.llm_model.create_chat_completion(messages=messages, functions=None, function_call=None, temperature=self.temperature, top_p=self.top_p,
                                                                 max_tokens=int(max_tokens), presence_penalty=self.presence_penalty, frequency_penalty=self.frequency_penalty, grammar=self.llm_grammar)
                content = response["choices"][0]["message"]["content"]
                logger.info(content)
                return {"response": response, "content": content}

        except Exception as exception:
            logger.info("Exception:", exception)
            return {"error": "ERROR", "message": "Error: "+str(exception)}

    def get_source(self):
        """
        Get the source.

        Returns:
            str: The source.
        """
        return "Local LLM"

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

    def get_models(self):
        """
        Returns:
            list: The models.
        """
        return self.model

    def verify_access_key(self, api_key):
        return True
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **7** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.config.config import get_config`
- `from superagi.lib.logger import logger`
- `from superagi.llms.base_llm import BaseLlm`
- `from superagi.helper.llm_loader import LLMLoader`

### Classes

#### `LocalLLM` (line 7)

No docstring

### Functions

#### `__init__(self, temperature=0.6, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT")` (line 8)

Args:
            model (str): The model.
            temperature (float): The temperature.
            max_tokens (int): The maximum number of tokens.
            top_p (float): The top p.
          

#### `chat_completion(self, messages, max_tokens=get_config("MAX_MODEL_TOKEN_LIMIT")` (line 35)

Call the chat completion.

        Args:
            messages (list): The messages.
            max_tokens (int): The maximum number of tokens.

        Returns:
            dict: The response.

#### `get_source(self)` (line 61)

Get the source.

        Returns:
            str: The source.

#### `get_api_key(self)` (line 70)

Returns:
            str: The API key.

#### `get_model(self)` (line 77)

Returns:
            str: The model.

#### `get_models(self)` (line 84)

Returns:
            list: The models.

#### `verify_access_key(self, api_key)` (line 91)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.llms.local_llm import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/helper/llm_loader.py](../superagi_helper_llm_loader.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.439824Z
