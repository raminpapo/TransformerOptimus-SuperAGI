# superagi/tools/jira/get_projects.py - Documentation

## File Metadata
- **Path**: `superagi/tools/jira/get_projects.py`
- **Type**: .py
- **Size**: 1,417 bytes
- **Lines**: 43
- **Words**: ~146
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type, List

from pydantic import BaseModel, Field

from superagi.tools.jira.tool import JiraIssueSchema, JiraTool

class GetProjectsSchema(BaseModel):
    pass


class GetProjectsTool(JiraTool):
    """
    Get Jira Projects tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name = "GetJiraProjects"
    description = "This tool is a wrapper around atlassian-python-api's Jira project API. Useful in fetching all the projects accessible to the user, discovering the total count of projects, or utilizing it as an interim step during project-based searches."
    args_schema: Type[GetProjectsSchema] = GetProjectsSchema

    def parse_projects(self, projects: List[dict]) -> List[dict]:
        parsed = []
        for project in projects:
            parsed.append({"id": project.id, "key": project.key, "name": project.name})
        return parsed

    def _execute(self) -> str:
        """
        Execute the get projects tool.

        Returns:
            Found <count> projects: <projects>
        """
        jira = self.build_jira_instance()
        projects = jira.projects()
        parsed_projects = self.parse_projects(projects)
        parsed_projects_str = (
                "Found " + str(len(parsed_projects)) + " projects:\n" + str(parsed_projects)
        )
        return parsed_projects_str
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **2** function(s)
- **3** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type, List`
- `from pydantic import BaseModel, Field`
- `from superagi.tools.jira.tool import JiraIssueSchema, JiraTool`

### Classes

#### `GetProjectsSchema` (line 7)

No docstring

#### `GetProjectsTool` (line 11)

Get Jira Projects tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `parse_projects(self, projects: List[dict])` (line 24)

No docstring

#### `_execute(self)` (line 30)

Execute the get projects tool.

        Returns:
            Found <count> projects: <projects>

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.jira.get_projects import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.100467Z
