# superagi/tools/jira/create_issue.py - Documentation

## File Metadata
- **Path**: `superagi/tools/jira/create_issue.py`
- **Type**: .py
- **Size**: 1,383 bytes
- **Lines**: 42
- **Words**: ~143
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import BaseModel, Field

from superagi.tools.jira.tool import JiraTool, JiraIssueSchema


class CreateIssueSchema(BaseModel):
    fields: dict = Field(
        ...,
        description='Dictionary of fields to create the Jira issue with. Format: {{"summary": "test issue", "project": "project_id", "description": "test description", "issuetype": {{"name": "Task"}}, "priority": {{"name": "Low"}}}}',
    )


class CreateIssueTool(JiraTool):
    """
    Create Jira Issue tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name = "CreateJiraIssue"
    description = "Create a new Jira issue."
    args_schema: Type[CreateIssueSchema] = CreateIssueSchema

    def _execute(self, fields: dict):
        """
        Execute the create issue tool.

        Args: fields (dict): Dictionary of fields to create the Jira issue with. Format: {"summary": "test issue",
        "project": "project_id", "description": "test description", "issuetype": {"name": "Task"}, "priority": {
        "name": "Low"}}

        Returns:
            The success message mentioning the key of the created issue.
        """
        jira = self.build_jira_instance()
        new_issue = jira.create_issue(fields=fields)
        return f"Issue '{new_issue.key}' created successfully!"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type`
- `from pydantic import BaseModel, Field`
- `from superagi.tools.jira.tool import JiraTool, JiraIssueSchema`

### Classes

#### `CreateIssueSchema` (line 8)

No docstring

#### `CreateIssueTool` (line 15)

Create Jira Issue tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, fields: dict)` (line 28)

Execute the create issue tool.

        Args: fields (dict): Dictionary of fields to create the Jira issue with. Format: {"summary": "test issue",
        "project": "project_id", "description": "test

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.jira.create_issue import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/jira/tool.py](../superagi_tools_jira_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.103853Z
