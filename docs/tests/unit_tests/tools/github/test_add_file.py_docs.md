# tests/unit_tests/tools/github/test_add_file.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/github/test_add_file.py`
- **Type**: .py
- **Size**: 2,268 bytes
- **Lines**: 69
- **Words**: ~141
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import MagicMock, patch

from superagi.helper.github_helper import GithubHelper
from superagi.tools.github.add_file import GithubAddFileTool, GithubAddFileSchema


def test_github_add_file_schema():
    schema = GithubAddFileSchema(
        repository_name="test_repo",
        base_branch="main",
        file_name="test_file",
        folder_path="test_folder",
        commit_message="test_commit",
        repository_owner="test_owner"
    )

    assert schema.repository_name == "test_repo"
    assert schema.base_branch == "main"
    assert schema.file_name == "test_file"
    assert schema.folder_path == "test_folder"
    assert schema.commit_message == "test_commit"
    assert schema.repository_owner == "test_owner"


@pytest.fixture
def github_add_file_tool():
    return GithubAddFileTool()


@patch.object(GithubHelper, "make_fork")
@patch.object(GithubHelper, "create_branch")
@patch.object(GithubHelper, "add_file")
@patch.object(GithubHelper, "create_pull_request")
def test_github_add_file_tool_execute(mock_make_fork, mock_create_branch, mock_add_file, mock_create_pull_request, github_add_file_tool):
    github_add_file_tool.toolkit_config.get_tool_config = MagicMock(side_effect=["test_token", "test_username"])

    mock_make_fork.return_value = 201
    mock_create_branch.return_value = 201
    mock_add_file.return_value = 201
    mock_create_pull_request.return_value = 201

    response = github_add_file_tool._execute(
        repository_name="test_repo",
        base_branch="main",
        commit_message="test_commit",
        repository_owner="test_owner",
        file_name="test_file",
        folder_path="test_folder"
    )

    assert response == "Pull request to add file/folder has been created"

    mock_make_fork.return_value = 422
    mock_create_branch.return_value = 422
    mock_add_file.return_value = 422
    mock_create_pull_request.return_value = 422

    response = github_add_file_tool._execute(
        repository_name="test_repo",
        base_branch="main",
        commit_message="test_commit",
        repository_owner="test_owner",
        file_name="test_file",
        folder_path="test_folder"
    )

    assert response == "Error: Unable to add file/folder to repository "

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import MagicMock, patch

from superagi.helper.github_helper import GithubHelper
from superagi.tools.github.add_file import GithubAddFileTool, GithubAddFileSchema


def test_github_add_file_schema`

### Functions

#### `test_github_add_file_schema()` (line 8)

No docstring

#### `github_add_file_tool()` (line 27)

No docstring

#### `test_github_add_file_tool_execute(mock_make_fork, mock_create_branch, mock_add_file, mock_create_pull_request, github_add_file_tool)` (line 35)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.github.test_add_file import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/github/add_file.py](../superagi_tools_github_add_file.py_docs.md)
- [superagi/helper/github_helper.py](../superagi_helper_github_helper.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.725580Z
