# tests/unit_tests/tools/jira/test_search_issues.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/jira/test_search_issues.py`
- **Type**: .py
- **Size**: 1,274 bytes
- **Lines**: 30
- **Words**: ~94
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import Mock, patch

from superagi.tools.jira.search_issues import SearchJiraTool

@patch("superagi.tools.jira.search_issues.JiraTool.build_jira_instance")
def test_search_jira_tool(mock_build_jira_instance):
    mock_jira_instance = Mock()
    mock_issue_1 = Mock()
    mock_issue_1.key = "TEST-1"
    mock_issue_1.fields.summary = "Test issue summary 1"
    mock_issue_1.fields.created = "2023-06-01T10:20:30.400Z"
    mock_issue_1.fields.priority.name = "High"
    mock_issue_1.fields.status.name = "Open"
    mock_issue_1.fields.assignee = None
    mock_issue_1.fields.issuelinks = []
    mock_issues = [mock_issue_1]
    mock_jira_instance.search_issues.return_value = mock_issues
    mock_build_jira_instance.return_value = mock_jira_instance
    tool = SearchJiraTool()
    query = 'summary ~ "test"'

    result = tool._execute(query)

    mock_jira_instance.search_issues.assert_called_once_with(query)
    assert "Found 1 issues" in result
    assert f"'key': '{mock_issue_1.key}'" in result
    assert f"'summary': '{mock_issue_1.fields.summary}'" in result
    assert f"'priority': '{mock_issue_1.fields.priority.name}'" in result
    assert f"'status': '{mock_issue_1.fields.status.name}'" in result
    assert "'related_issues': {}" in result
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import Mock, patch`
- `from superagi.tools.jira.search_issues import SearchJiraTool`

### Functions

#### `test_search_jira_tool(mock_build_jira_instance)` (line 6)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.jira.test_search_issues import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/jira/search_issues.py](../superagi_tools_jira_search_issues.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.682794Z
