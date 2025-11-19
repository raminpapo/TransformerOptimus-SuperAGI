# superagi/tools/resource/resource_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/resource/resource_toolkit.py`
- **Type**: .py
- **Size**: 852 bytes
- **Lines**: 22
- **Words**: ~65
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from typing import List
from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration
from superagi.tools.resource.query_resource import QueryResourceTool
from superagi.types.key_type import ToolConfigKeyType


class JiraToolkit(BaseToolkit, ABC):
    name: str = "Resource Toolkit"
    description: str = "Toolkit containing tools for Resource integration"

    def get_tools(self) -> List[BaseTool]:
        return [
            QueryResourceTool(),
        ]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="RESOURCE_VECTOR_STORE", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret = True),
            ToolConfiguration(key="RESOURCE_VECTOR_STORE_INDEX_NAME", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=True)
        ]

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import ABC`
- `from typing import List`
- `from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration`
- `from superagi.tools.resource.query_resource import QueryResourceTool`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `JiraToolkit` (line 8)

No docstring

### Functions

#### `get_tools(self)` (line 12)

No docstring

#### `get_env_keys(self)` (line 17)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.resource.resource_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/resource/query_resource.py](../superagi_tools_resource_query_resource.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.241117Z
