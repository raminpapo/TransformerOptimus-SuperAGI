# superagi/tools/file/delete_file.py - Documentation

## File Metadata
- **Path**: `superagi/tools/file/delete_file.py`
- **Type**: .py
- **Size**: 2,064 bytes
- **Lines**: 64
- **Words**: ~168
- **Last Modified**: See git history

---

## Original Source Code

```python
import os
from typing import Type

from pydantic import BaseModel, Field

from superagi.helper.resource_helper import ResourceHelper
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent import Agent
from superagi.tools.base_tool import BaseTool
from superagi.types.storage_types import StorageType
from superagi.config.config import get_config
from superagi.helper.s3_helper import S3Helper


class DeleteFileInput(BaseModel):
    """Input for CopyFileTool."""
    file_name: str = Field(..., description="Name of the file to delete")


class DeleteFileTool(BaseTool):
    """
    Delete File tool

    Attributes:
        name : The name.
        agent_id: The agent id.
        description : The description.
        args_schema : The args schema.
    """
    name: str = "Delete File"
    agent_id: int = None
    agent_execution_id:int = None
    args_schema: Type[BaseModel] = DeleteFileInput
    description: str = "Delete a file"

    def _execute(self, file_name: str):
        """
        Execute the delete file tool.

        Args:
            file_name : The name of the file to delete.

        Returns:
            success or error message.
        """
        final_path = ResourceHelper.get_agent_write_resource_path(file_name, Agent.get_agent_from_id(
            session=self.toolkit_config.session,
            agent_id=self.agent_id),
          AgentExecution.get_agent_execution_from_id(
              session=self.toolkit_config.session,
              agent_execution_id=self.agent_execution_id))
        
        if StorageType.get_storage_type(get_config("STORAGE_TYPE", StorageType.FILE.value)) == StorageType.S3:
            try:
                S3Helper().delete_file(final_path)
                return "File deleted successfully."
            except Exception as err:
                return f"Error: {err}"
        else:
            try:
                os.remove(final_path)
                return "File deleted successfully."
            except Exception as err:
                return f"Error: {err}"
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import os
from typing import Type

from pydantic import BaseModel, Field

from superagi.helper.resource_helper import ResourceHelper
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent import Agent
from superagi.tools.base_tool import BaseTool
from superagi.types.storage_types import StorageType
from superagi.config.config import get_config
from superagi.helper.s3_helper import S3Helper


class DeleteFileInput`

### Classes

#### `DeleteFileInput` (line 15)

Input for CopyFileTool.

#### `DeleteFileTool` (line 20)

Delete File tool

    Attributes:
        name : The name.
        agent_id: The agent id.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, file_name: str)` (line 36)

Execute the delete file tool.

        Args:
            file_name : The name of the file to delete.

        Returns:
            success or error message.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.file.delete_file import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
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

**Generated**: 2025-11-19T02:09:30.152919Z
