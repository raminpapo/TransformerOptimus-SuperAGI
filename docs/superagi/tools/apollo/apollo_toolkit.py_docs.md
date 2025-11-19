# superagi/tools/apollo/apollo_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/apollo/apollo_toolkit.py`
- **Type**: .py
- **Size**: 637 bytes
- **Lines**: 18
- **Words**: ~56
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from typing import List

from superagi.tools.apollo.apollo_search import ApolloSearchTool
from superagi.tools.base_tool import BaseToolkit, BaseTool, ToolConfiguration
from superagi.types.key_type import ToolConfigKeyType


class ApolloToolkit(BaseToolkit, ABC):
    name: str = "ApolloToolkit"
    description: str = "Apollo Tool kit contains all tools related to apollo.io tasks"

    def get_tools(self) -> List[BaseTool]:
        return [ApolloSearchTool()]

    def get_env_keys(self) -> List[str]:
        return [ToolConfiguration(key="APOLLO_SEARCH_KEY", key_type=ToolConfigKeyType.STRING, is_required=True)]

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
- `from superagi.tools.apollo.apollo_search import ApolloSearchTool`
- `from superagi.tools.base_tool import BaseToolkit, BaseTool, ToolConfiguration`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `ApolloToolkit` (line 9)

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
from superagi.tools.apollo.apollo_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/apollo/apollo_search.py](../superagi_tools_apollo_apollo_search.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.198037Z
