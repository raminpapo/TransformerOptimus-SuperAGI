# superagi/tools/jira/tool.py - Documentation

## File Metadata
- **Path**: `superagi/tools/jira/tool.py`
- **Type**: .py
- **Size**: 1,116 bytes
- **Lines**: 46
- **Words**: ~106
- **Last Modified**: See git history

---

## Original Source Code

```python
import os

import requests
from typing import List, Type
from pydantic import BaseModel, Field

from superagi.config.config import get_config
from superagi.tools.base_tool import BaseTool
from jira import JIRA

class JiraIssueSchema(BaseModel):
    issue_key: str = Field(
        ...,
        description="The key of the Jira issue.",
    )
    fields: dict = Field(
        ...,
        description="The fields to update for the Jira issue.",
    )


class JiraTool(BaseTool):
    """
    Jira tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    def build_jira_instance(self) -> dict:
        """
        Build a Jira instance.

        Returns:
            The Jira instance.
        """
        jira_instance_url = self.get_tool_config("JIRA_INSTANCE_URL")
        jira_username = self.get_tool_config("JIRA_USERNAME")
        jira_api_token = self.get_tool_config("JIRA_API_TOKEN")
        jira = JIRA(
            server=jira_instance_url,
            basic_auth=(jira_username, jira_api_token)
        )
        return jira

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

import requests
from typing import List, Type
from pydantic import BaseModel, Field

from superagi.config.config import get_config
from superagi.tools.base_tool import BaseTool
from jira import JIRA

class JiraIssueSchema`

### Classes

#### `JiraIssueSchema` (line 11)

No docstring

#### `JiraTool` (line 22)

Jira tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `build_jira_instance(self)` (line 31)

Build a Jira instance.

        Returns:
            The Jira instance.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.jira.tool import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.094556Z
