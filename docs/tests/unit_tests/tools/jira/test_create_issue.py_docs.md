# tests/unit_tests/tools/jira/test_create_issue.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/jira/test_create_issue.py`
- **Type**: .py
- **Size**: 937 bytes
- **Lines**: 28
- **Words**: ~68
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import Mock, patch
from superagi.tools.jira.create_issue import CreateIssueTool

CreateIssueTool
@patch("superagi.tools.jira.create_issue.JiraTool.build_jira_instance")
def test_create_issue_tool(mock_build_jira_instance):
    # Arrange
    mock_jira_instance = Mock()
    mock_new_issue = Mock()
    mock_new_issue.key = "TEST-1"
    mock_jira_instance.create_issue.return_value = mock_new_issue
    mock_build_jira_instance.return_value = mock_jira_instance
    tool = CreateIssueTool()
    fields = {
        "summary": "test issue",
        "project": "project_id",
        "description": "test description",
        "issuetype": {"name": "Task"},
        "priority": {"name": "Low"},
    }

    # Act
    result = tool._execute(fields)

    # Assert
    mock_jira_instance.create_issue.assert_called_once_with(fields=fields)
    assert result == f"Issue '{mock_new_issue.key}' created successfully!"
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
from superagi.tools.jira.create_issue import CreateIssueTool

CreateIssueTool`

### Functions

#### `test_create_issue_tool(mock_build_jira_instance)` (line 7)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.jira.test_create_issue import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/jira/create_issue.py](../superagi_tools_jira_create_issue.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.678388Z
