# tests/unit_tests/tools/jira/test_get_projects.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/jira/test_get_projects.py`
- **Type**: .py
- **Size**: 841 bytes
- **Lines**: 29
- **Words**: ~71
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import patch, Mock

from superagi.tools.jira.get_projects import GetProjectsTool

@patch("superagi.tools.jira.get_projects.JiraTool.build_jira_instance")
def test_get_projects_tool(mock_build_jira_instance):
    # Arrange
    mock_jira_instance = Mock()
    mock_project_1 = Mock()
    mock_project_1.id = "123"
    mock_project_1.key = "PRJ1"
    mock_project_1.name = "Project 1"

    mock_projects = [mock_project_1]
    mock_jira_instance.projects.return_value = mock_projects
    mock_build_jira_instance.return_value = mock_jira_instance

    tool = GetProjectsTool()

    # Act
    result = tool._execute()

    # Assert
    mock_jira_instance.projects.assert_called_once()
    assert "Found 1 projects" in result
    assert "123" in result
    assert "PRJ1" in result
    assert "Project 1" in result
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
from unittest.mock import patch, Mock

from superagi.tools.jira.get_projects import GetProjectsTool`

### Functions

#### `test_get_projects_tool(mock_build_jira_instance)` (line 7)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.jira.test_get_projects import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/jira/get_projects.py](../superagi_tools_jira_get_projects.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.681254Z
