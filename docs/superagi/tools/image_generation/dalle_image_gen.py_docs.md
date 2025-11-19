# superagi/tools/image_generation/dalle_image_gen.py - Documentation

## File Metadata
- **Path**: `superagi/tools/image_generation/dalle_image_gen.py`
- **Type**: .py
- **Size**: 2,890 bytes
- **Lines**: 72
- **Words**: ~309
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type, Optional

import requests
from pydantic import BaseModel, Field

from superagi.image_llms.openai_dalle import OpenAiDalle
from superagi.llms.base_llm import BaseLlm
from superagi.resource_manager.file_manager import FileManager
from superagi.models.toolkit import Toolkit
from superagi.models.configuration import Configuration
from superagi.tools.base_tool import BaseTool

class DalleImageGenInput(BaseModel):
    prompt: str = Field(..., description="Prompt for Image Generation to be used by Dalle.")
    size: int = Field(..., description="Size of the image to be Generated. default size is 512")
    num: int = Field(..., description="Number of Images to be generated. default num is 2")
    image_names: list = Field(..., description="Image Names for the generated images, example 'image_1.png'. Only include the image name. Don't include path.")


class DalleImageGenTool(BaseTool):
    """
    Dalle Image Generation tool

    Attributes:
        name : Name of the tool
        description : The description
        args_schema : The args schema
        agent_id : The agent id
        resource_manager : Manages the file resources
    """
    name: str = "DalleImageGeneration"
    args_schema: Type[BaseModel] = DalleImageGenInput
    description: str = "Generate Images using Dalle"
    agent_id: int = None
    agent_execution_id: int = None
    resource_manager: Optional[FileManager] = None

    # class Config:
    #     arbitrary_types_allowed = True

    def _execute(self, prompt: str, image_names: list, size: int = 512, num: int = 2):
        """
        Execute the Dalle Image Generation tool.

        Args:
            prompt : The prompt for image generation.
            size : The size of the image to be generated.
            num : The number of images to be generated.
            image_names (list): The name of the image to be generated.

        Returns:
            Image generated successfully message if image is generated or error message.
        """
        session = self.toolkit_config.session
        toolkit = session.query(Toolkit).filter(Toolkit.id == self.toolkit_config.toolkit_id).first()
        organisation_id = toolkit.organisation_id
        if size not in [256, 512, 1024]:
            size = min([256, 512, 1024], key=lambda x: abs(x - size))

        api_key = self.get_tool_config("OPENAI_API_KEY")
        if api_key is None:
            return "Enter your OpenAi api key in the configuration"

        response = OpenAiDalle(api_key=api_key, number_of_results=num).generate_image(
            prompt, size)
        response = response.__dict__
        response = response['_previous']['data']
        for i in range(num):
            data = requests.get(response[i]['url']).content
            self.resource_manager.write_binary_file(image_names[i], data)
        return "Images downloaded successfully"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **1** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type, Optional`
- `import requests
from pydantic import BaseModel, Field

from superagi.image_llms.openai_dalle import OpenAiDalle
from superagi.llms.base_llm import BaseLlm
from superagi.resource_manager.file_manager import FileManager
from superagi.models.toolkit import Toolkit
from superagi.models.configuration import Configuration
from superagi.tools.base_tool import BaseTool

class DalleImageGenInput`

### Classes

#### `DalleImageGenInput` (line 13)

No docstring

#### `DalleImageGenTool` (line 20)

Dalle Image Generation tool

    Attributes:
        name : Name of the tool
        description : The description
        args_schema : The args schema
        agent_id : The agent id
        resourc

#### `Config` (line 38)

No docstring

### Functions

#### `_execute(self, prompt: str, image_names: list, size: int = 512, num: int = 2)` (line 41)

Execute the Dalle Image Generation tool.

        Args:
            prompt : The prompt for image generation.
            size : The size of the image to be generated.
            num : The number of 

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.image_generation.dalle_image_gen import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/models/configuration.py](../superagi_models_configuration.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/resource_manager/file_manager.py](../superagi_resource_manager_file_manager.py_docs.md)
- [superagi/image_llms/openai_dalle.py](../superagi_image_llms_openai_dalle.py_docs.md)
- [superagi/models/toolkit.py](../superagi_models_toolkit.py_docs.md)
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.120972Z
