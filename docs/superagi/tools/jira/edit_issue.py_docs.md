# superagi/tools/jira/edit_issue.py - Documentation

## File Metadata
- **Path**: `superagi/tools/jira/edit_issue.py`
- **Type**: .py
- **Size**: 1,636 bytes
- **Lines**: 51
- **Words**: ~174
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import Field, BaseModel

from superagi.tools.jira.tool import JiraTool, JiraIssueSchema


class EditIssueSchema(BaseModel):
    key: str = Field(
        ...,
        description="Issue key or id in Jira",
    )
    fields: dict = Field(
        ...,
        description='Dictionary of fields to create the Jira issue with. Format: {{"summary": "test issue", "project": "project_id", "description": "test description", "issuetype": {{"name": "Task"}}, "priority": {{"name": "Low"}}}}',
    )


class EditIssueTool(JiraTool):
    """
    Edit Jira Issue tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name = "EditJiraIssue"
    description = "Edit a Jira issue."
    args_schema: Type[EditIssueSchema] = EditIssueSchema

    def _execute(self, key: str, fields: dict):
        """
        Execute the edit issue tool.

        Args:
            key : Issue key or id in Jira
            fields (dict): Dictionary of fields to create the Jira issue with. Format: {"summary": "test issue",
            "project": "project_id", "description": "test description", "issuetype": {"name": "Task"}, "priority": {
            "name": "Low"}}

        Returns:
            The success message mentioning key of the edited issue or Issue not found!
        """
        jira = self.build_jira_instance()
        issues = jira.search_issues(f"key={key}")
        if issues:
            issues[0].update(fields=fields)
            return f"Issue '{issues[0].key}' created successfully!"
        return f"Issue not found!"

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
- `from pydantic import Field, BaseModel`
- `from superagi.tools.jira.tool import JiraTool, JiraIssueSchema`

### Classes

#### `EditIssueSchema` (line 8)

No docstring

#### `EditIssueTool` (line 19)

Edit Jira Issue tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, key: str, fields: dict)` (line 32)

Execute the edit issue tool.

        Args:
            key : Issue key or id in Jira
            fields (dict): Dictionary of fields to create the Jira issue with. Format: {"summary": "test issue",
 

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.jira.edit_issue import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.102288Z
