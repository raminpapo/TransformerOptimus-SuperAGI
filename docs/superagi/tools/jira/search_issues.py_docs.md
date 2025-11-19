# superagi/tools/jira/search_issues.py - Documentation

## File Metadata
- **Path**: `superagi/tools/jira/search_issues.py`
- **Type**: .py
- **Size**: 3,715 bytes
- **Lines**: 97
- **Words**: ~364
- **Last Modified**: See git history

---

## Original Source Code

```python
import json
from typing import Type, Dict, List

from pydantic import Field, BaseModel

from superagi.helper.token_counter import TokenCounter
from superagi.tools.jira.tool import JiraTool


class SearchIssueSchema(BaseModel):
    query: str = Field(
        ...,
        description="JQL query string to search issues. For example, to find all the issues in project \"Test\" assigned to the me, you would pass in the following string: project = Test AND assignee = currentUser() or to find issues with summaries that contain the word \"test\", you would pass in the following string: summary ~ 'test'.",
    )


class SearchJiraTool(JiraTool):
    """
    Search Jira Issues tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name = "SearchJiraIssues"
    description = "This tool is a wrapper around atlassian-python-api's Jira jql API, useful when you need to search for Jira issues."
    args_schema: Type[SearchIssueSchema] = SearchIssueSchema

    def _execute(self, query: str) -> str:
        """
        Execute the search issues tool.

        Args:
            query : JQL query string to search issues. For example, to find all the issues in project "Test"
        assigned to, you would pass in the following string: project = Test AND assignee = currentUser() or to
        find issues with summaries that contain the word "test", you would pass in the following string: summary ~
        'test'.

        Returns:
            The list of issues matching the query.
        """
        jira = self.build_jira_instance()
        issues = jira.search_issues(query)
        parsed_issues = self.parse_issues(issues)
        parsed_issues_str = (
                "Found " + str(len(parsed_issues)) + " issues:\n" + str(parsed_issues)
        )
        return parsed_issues_str

    def parse_issues(self, issues: List) -> List[dict]:
        """
        Parse the issues returned by the Jira API.

        Args:
            issues : List of issues returned by the Jira API.

        Returns:
            List of parsed issues.
        """
        parsed = []
        for issue in issues:
            key = issue.key
            summary = issue.fields.summary
            created = issue.fields.created[0:10]
            priority = issue.fields.priority.name
            status = issue.fields.status.name
            try:
                assignee = issue.fields.assignee.displayName
            except Exception:
                assignee = "None"
            rel_issues = {}
            for related_issue in issue.fields.issuelinks:
                if "inwardIssue" in related_issue.keys():
                    rel_type = related_issue.type.inward
                    rel_key = related_issue.inwardIssue.key
                    rel_summary = related_issue.inwardIssue.fields.summary
                if "outwardIssue" in related_issue.keys():
                    rel_type = related_issue.type.outward
                    rel_key = related_issue.outwardIssue.key
                    rel_summary = related_issue.outwardIssue.fields.summary
                rel_issues = {"type": rel_type, "key": rel_key, "summary": rel_summary}
            parsed.append(
                {
                    "key": key,
                    "summary": summary,
                    "created": created,
                    "assignee": assignee,
                    "priority": priority,
                    "status": status,
                    "related_issues": rel_issues,
                }
            )
            if TokenCounter.count_text_tokens(json.dumps(parsed)) > self.max_token_limit:
                break
        return parsed

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json
from typing import Type, Dict, List

from pydantic import Field, BaseModel

from superagi.helper.token_counter import TokenCounter
from superagi.tools.jira.tool import JiraTool


class SearchIssueSchema`

### Classes

#### `SearchIssueSchema` (line 10)

No docstring

#### `SearchJiraTool` (line 17)

Search Jira Issues tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, query: str)` (line 30)

Execute the search issues tool.

        Args:
            query : JQL query string to search issues. For example, to find all the issues in project "Test"
        assigned to, you would pass in the f

#### `parse_issues(self, issues: List)` (line 51)

Parse the issues returned by the Jira API.

        Args:
            issues : List of issues returned by the Jira API.

        Returns:
            List of parsed issues.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.jira.search_issues import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/token_counter.py](../superagi_helper_token_counter.py_docs.md)
- [superagi/tools/jira/tool.py](../superagi_tools_jira_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.092768Z
