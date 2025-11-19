# superagi/tools/instagram_tool/instagram_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/instagram_tool/instagram_toolkit.py`
- **Type**: .py
- **Size**: 860 bytes
- **Lines**: 18
- **Words**: ~72
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from typing import List
from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration
from superagi.tools.instagram_tool.instagram import InstagramTool
from superagi.types.key_type import ToolConfigKeyType

class InstagramToolkit(BaseToolkit, ABC):
    name: str = "Instagram Toolkit"
    description: str = "Toolkit containing tools for posting AI generated photo on Instagram. Posts only one photo in a run "

    def get_tools(self) -> List[BaseTool]:
        return [InstagramTool()]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="META_USER_ACCESS_TOKEN", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=True),
            ToolConfiguration(key="FACEBOOK_PAGE_ID", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False)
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
- `from superagi.tools.instagram_tool.instagram import InstagramTool`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `InstagramToolkit` (line 7)

No docstring

### Functions

#### `get_tools(self)` (line 11)

No docstring

#### `get_env_keys(self)` (line 14)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.instagram_tool.instagram_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/instagram_tool/instagram.py](../superagi_tools_instagram_tool_instagram.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.132960Z
