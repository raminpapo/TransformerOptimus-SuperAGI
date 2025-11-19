# tests/unit_tests/tools/jira/test_edit_issue.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/jira/test_edit_issue.py`
- **Type**: .py
- **Size**: 986 bytes
- **Lines**: 32
- **Words**: ~72
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import Mock, patch

from superagi.tools.jira.edit_issue import EditIssueTool


@patch("superagi.tools.jira.edit_issue.JiraTool.build_jira_instance")
def test_edit_issue_tool(mock_build_jira_instance):
    # Arrange
    mock_jira_instance = Mock()
    mock_issue = Mock()
    mock_issue.key = "TEST-1"
    mock_jira_instance.search_issues.return_value = [mock_issue]
    mock_build_jira_instance.return_value = mock_jira_instance
    tool = EditIssueTool()
    key = "TEST-1"
    fields = {
        "summary": "test issue",
        "project": "project_id",
        "description": "test description",
        "issuetype": {"name": "Task"},
        "priority": {"name": "Low"},
    }

    # Act
    result = tool._execute(key, fields)

    # Assert
    mock_jira_instance.search_issues.assert_called_once_with(f"key={key}")
    mock_issue.update.assert_called_once_with(fields=fields)
    assert result == f"Issue '{mock_issue.key}' created successfully!"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import Mock, patch

from superagi.tools.jira.edit_issue import EditIssueTool`

### Functions

#### `test_edit_issue_tool(mock_build_jira_instance)` (line 8)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.jira.test_edit_issue import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/jira/edit_issue.py](../superagi_tools_jira_edit_issue.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.679814Z
