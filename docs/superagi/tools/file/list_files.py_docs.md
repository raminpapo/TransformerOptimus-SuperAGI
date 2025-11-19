# superagi/tools/file/list_files.py - Documentation

## File Metadata
- **Path**: `superagi/tools/file/list_files.py`
- **Type**: .py
- **Size**: 2,694 bytes
- **Lines**: 70
- **Words**: ~193
- **Last Modified**: See git history

---

## Original Source Code

```python
import os
from typing import Type

from pydantic import BaseModel, Field

from superagi.helper.resource_helper import ResourceHelper
from superagi.helper.s3_helper import S3Helper
from superagi.tools.base_tool import BaseTool
from superagi.models.agent import Agent
from superagi.types.storage_types import StorageType
from superagi.config.config import get_config


class ListFileInput(BaseModel):
    pass


class ListFileTool(BaseTool):
    """
    List File tool

    Attributes:
        name : The name.
        agent_id: The agent id.
        description : The description.
        args_schema : The args schema.
    """
    name: str = "List File"
    agent_id: int = None
    args_schema: Type[BaseModel] = ListFileInput
    description: str = "lists files in a directory recursively"

    def _execute(self):
        """
        Execute the list file tool.

        Args:
            directory : The directory to list files in.

        Returns:
            list of files in directory.
        """
        input_directory = ResourceHelper.get_root_input_dir()
        #output_directory = ResourceHelper.get_root_output_dir()
        if "{agent_id}" in input_directory:
            input_directory = ResourceHelper.get_formatted_agent_level_path(agent=Agent
                                                                            .get_agent_from_id(session=self
                                                                                               .toolkit_config.session,
                                                                                               agent_id=self.agent_id),
                                                                            path=input_directory)
        # if "{agent_id}" in output_directory:
        #     output_directory = output_directory.replace("{agent_id}", str(self.agent_id))
        input_files = self.list_files(input_directory)
        # output_files = self.list_files(output_directory)
        return input_files #+ output_files

    def list_files(self, directory):
        if StorageType.get_storage_type(get_config("STORAGE_TYPE", StorageType.FILE.value)) == StorageType.S3:
            return S3Helper().list_files_from_s3(directory)
        found_files = []
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.startswith(".") or "__pycache__" in root:
                    continue
                # relative_path = os.path.join(root, file)
                # input_directory = ResourceHelper.get_root_input_dir()
                # relative_path = relative_path.split(input_directory)[1]
                found_files.append(file)
        return found_files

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

- `import os
from typing import Type

from pydantic import BaseModel, Field

from superagi.helper.resource_helper import ResourceHelper
from superagi.helper.s3_helper import S3Helper
from superagi.tools.base_tool import BaseTool
from superagi.models.agent import Agent
from superagi.types.storage_types import StorageType
from superagi.config.config import get_config


class ListFileInput`

### Classes

#### `ListFileInput` (line 14)

No docstring

#### `ListFileTool` (line 18)

List File tool

    Attributes:
        name : The name.
        agent_id: The agent id.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self)` (line 33)

Execute the list file tool.

        Args:
            directory : The directory to list files in.

        Returns:
            list of files in directory.

#### `list_files(self, directory)` (line 57)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.file.list_files import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/helper/resource_helper.py](../superagi_helper_resource_helper.py_docs.md)
- [superagi/helper/s3_helper.py](../superagi_helper_s3_helper.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/types/storage_types.py](../superagi_types_storage_types.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.154998Z
