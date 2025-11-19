# superagi/tools/google_search/google_search_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/google_search/google_search_toolkit.py`
- **Type**: .py
- **Size**: 913 bytes
- **Lines**: 21
- **Words**: ~74
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from typing import List
from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration
from superagi.tools.google_search.google_search import GoogleSearchTool
from superagi.models.tool_config import ToolConfig
from superagi.types.key_type import ToolConfigKeyType


class GoogleSearchToolkit(BaseToolkit, ABC):
    name: str = "Google Search Toolkit"
    description: str = "Toolkit containing tools for performing Google search and extracting snippets and webpages"

    def get_tools(self) -> List[BaseTool]:
        return [GoogleSearchTool()]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="GOOGLE_API_KEY", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret = True),
            ToolConfiguration(key="SEARCH_ENGINE_ID", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=True)
        ]

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **6** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import ABC`
- `from typing import List`
- `from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration`
- `from superagi.tools.google_search.google_search import GoogleSearchTool`
- `from superagi.models.tool_config import ToolConfig`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `GoogleSearchToolkit` (line 9)

No docstring

### Functions

#### `get_tools(self)` (line 13)

No docstring

#### `get_env_keys(self)` (line 16)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.google_search.google_search_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/models/tool_config.py](../superagi_models_tool_config.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/google_search/google_search.py](../superagi_tools_google_search_google_search.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.144789Z
