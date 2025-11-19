# tests/unit_tests/tools/github/test_github_delete.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/github/test_github_delete.py`
- **Type**: .py
- **Size**: 2,136 bytes
- **Lines**: 42
- **Words**: ~128
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import MagicMock, patch

from superagi.tools.github.delete_file import GithubDeleteFileTool, GithubDeleteFileSchema


def test_github_delete_file_tool():
    # Test case: Successfully delete a file and create a pull request
    with patch("superagi.tools.github.delete_file.GithubHelper") as mock_github_helper:
        mock_github_helper.return_value.make_fork.return_value = 201
        mock_github_helper.return_value.create_branch.return_value = 201
        mock_github_helper.return_value.sync_branch.return_value = None
        mock_github_helper.return_value.delete_file.return_value = 200
        mock_github_helper.return_value.create_pull_request.return_value = 201

        tool = GithubDeleteFileTool()
        tool.toolkit_config.get_tool_config = MagicMock(side_effect=["GITHUB_ACCESS_TOKEN", "GITHUB_USERNAME"])

        args = GithubDeleteFileSchema(
            repository_name="test_repo",
            base_branch="main",
            file_name="test_file.txt",
            folder_path="test_folder",
            commit_message="Delete test_file.txt",
            repository_owner="test_owner"
        )

        result = tool._execute("test_repo", "main", "test_file.txt", "Delete test_file.txt", "test_owner")
        assert result == "Pull request to Delete test_file.txt has been created"

    # Test case: Error while deleting file
    with patch("superagi.tools.github.delete_file.GithubHelper") as mock_github_helper:
        mock_github_helper.return_value.make_fork.return_value = 201
        mock_github_helper.return_value.create_branch.return_value = 201
        mock_github_helper.return_value.sync_branch.return_value = None
        mock_github_helper.return_value.delete_file.return_value = 400
        mock_github_helper.return_value.create_pull_request.return_value = 201

        tool = GithubDeleteFileTool()
        tool.toolkit_config.get_tool_config = MagicMock(side_effect=["GITHUB_ACCESS_TOKEN", "GITHUB_USERNAME"])

        result = tool._execute("test_repo", "main", "test_file.txt", "Delete test_file.txt", "test_owner")
        assert result == "Error while deleting file"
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

- `from unittest.mock import MagicMock, patch`
- `from superagi.tools.github.delete_file import GithubDeleteFileTool, GithubDeleteFileSchema`

### Functions

#### `test_github_delete_file_tool()` (line 6)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.github.test_github_delete import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/github/delete_file.py](../superagi_tools_github_delete_file.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.727376Z
