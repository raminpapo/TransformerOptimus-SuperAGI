# superagi/image_llms/openai_dalle.py - Documentation

## File Metadata
- **Path**: `superagi/image_llms/openai_dalle.py`
- **Type**: .py
- **Size**: 1,274 bytes
- **Lines**: 46
- **Words**: ~107
- **Last Modified**: See git history

---

## Original Source Code

```python
import openai

from superagi.config.config import get_config
from superagi.image_llms.base_image_llm import BaseImageLlm


class OpenAiDalle(BaseImageLlm):
    def __init__(self, api_key, image_model=None, number_of_results=1):
        """
        Args:
            api_key (str): The OpenAI API key.
            image_model (str): The image model.
            number_of_results (int): The number of results.
        """
        self.number_of_results = number_of_results
        self.api_key = api_key
        self.image_model = image_model
        openai.api_key = api_key
        openai.api_base = get_config("OPENAI_API_BASE", "https://api.openai.com/v1")

    def get_image_model(self):
        """
        Returns:
            str: The image model.
        """
        return self.image_model

    def generate_image(self, prompt: str, size: int = 512):
        """
        Call the OpenAI image API.

        Args:
            prompt (str): The prompt.
            size (int): The size.
            num (int): The number of images.

        Returns:
            dict: The response.
        """
        response = openai.Image.create(
            prompt=prompt,
            n=self.number_of_results,
            size=f"{size}x{size}"
        )
        return response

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

- `import openai

from superagi.config.config import get_config
from superagi.image_llms.base_image_llm import BaseImageLlm


class OpenAiDalle`

### Classes

#### `OpenAiDalle` (line 7)

No docstring

### Functions

#### `__init__(self, api_key, image_model=None, number_of_results=1)` (line 8)

Args:
            api_key (str): The OpenAI API key.
            image_model (str): The image model.
            number_of_results (int): The number of results.

#### `get_image_model(self)` (line 21)

Returns:
            str: The image model.

#### `generate_image(self, prompt: str, size: int = 512)` (line 28)

Call the OpenAI image API.

        Args:
            prompt (str): The prompt.
            size (int): The size.
            num (int): The number of images.

        Returns:
            dict: The r

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.image_llms.openai_dalle import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/image_llms/base_image_llm.py](../superagi_image_llms_base_image_llm.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.443437Z
