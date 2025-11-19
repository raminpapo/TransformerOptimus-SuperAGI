# superagi/tools/jira/jira_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/jira/jira_toolkit.py`
- **Type**: .py
- **Size**: 1,255 bytes
- **Lines**: 30
- **Words**: ~88
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from typing import List
from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration
from superagi.tools.jira.create_issue import CreateIssueTool
from superagi.tools.jira.edit_issue import EditIssueTool
from superagi.tools.jira.get_projects import GetProjectsTool
from superagi.tools.jira.search_issues import SearchJiraTool
from superagi.types.key_type import ToolConfigKeyType
from superagi.models.tool_config import ToolConfig


class JiraToolkit(BaseToolkit, ABC):
    name: str = "Jira Toolkit"
    description: str = "Toolkit containing tools for Jira integration"

    def get_tools(self) -> List[BaseTool]:
        return [
            CreateIssueTool(),
            EditIssueTool(),
            GetProjectsTool(),
            SearchJiraTool(),
        ]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="JIRA_INSTANCE_URL", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret = False),
            ToolConfiguration(key="JIRA_USERNAME", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False),
            ToolConfiguration(key="JIRA_API_TOKEN", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=True)
        ]

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **9** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import ABC`
- `from typing import List`
- `from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration`
- `from superagi.tools.jira.create_issue import CreateIssueTool`
- `from superagi.tools.jira.edit_issue import EditIssueTool`
- `from superagi.tools.jira.get_projects import GetProjectsTool`
- `from superagi.tools.jira.search_issues import SearchJiraTool`
- `from superagi.types.key_type import ToolConfigKeyType`
- `from superagi.models.tool_config import ToolConfig`

### Classes

#### `JiraToolkit` (line 12)

No docstring

### Functions

#### `get_tools(self)` (line 16)

No docstring

#### `get_env_keys(self)` (line 24)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.jira.jira_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/jira/get_projects.py](../superagi_tools_jira_get_projects.py_docs.md)
- [superagi/tools/jira/search_issues.py](../superagi_tools_jira_search_issues.py_docs.md)
- [superagi/tools/jira/edit_issue.py](../superagi_tools_jira_edit_issue.py_docs.md)
- [superagi/models/tool_config.py](../superagi_models_tool_config.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/jira/create_issue.py](../superagi_tools_jira_create_issue.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.098962Z
