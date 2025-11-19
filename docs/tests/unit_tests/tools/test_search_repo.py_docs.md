# tests/unit_tests/tools/test_search_repo.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/test_search_repo.py`
- **Type**: .py
- **Size**: 1,468 bytes
- **Lines**: 45
- **Words**: ~77
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import MagicMock, patch

import pytest

from superagi.tools.github.search_repo import GithubRepoSearchTool, GithubSearchRepoSchema


def test_github_search_repo_schema():
    schema = GithubSearchRepoSchema(
        repository_name="test-repo",
        repository_owner="test-owner",
        file_name="test-file",
        folder_path="test-path",
    )

    assert schema.repository_name == "test-repo"
    assert schema.repository_owner == "test-owner"
    assert schema.file_name == "test-file"
    assert schema.folder_path == "test-path"


@pytest.fixture
def github_repo_search_tool():
    return GithubRepoSearchTool()


@patch("superagi.tools.github.search_repo.GithubHelper")
def test_execute(github_helper_mock, github_repo_search_tool):
    github_helper_instance = github_helper_mock.return_value
    github_helper_instance.get_content_in_file.return_value = "test-content"

    github_repo_search_tool.toolkit_config.get_tool_config = MagicMock(side_effect=["test-token", "test-username"])
    result = github_repo_search_tool._execute(
        repository_owner="test-owner",
        repository_name="test-repo",
        file_name="test-file",
        folder_path="test-path",
    )

    github_helper_mock.assert_called_once_with("test-token", "test-username")
    github_helper_instance.get_content_in_file.assert_called_once_with(
        "test-owner", "test-repo", "test-file", "test-path"
    )
    assert result == "test-content"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import MagicMock, patch`
- `import pytest

from superagi.tools.github.search_repo import GithubRepoSearchTool, GithubSearchRepoSchema


def test_github_search_repo_schema`

### Functions

#### `test_github_search_repo_schema()` (line 8)

No docstring

#### `github_repo_search_tool()` (line 23)

No docstring

#### `test_execute(github_helper_mock, github_repo_search_tool)` (line 28)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.test_search_repo import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/github/search_repo.py](../superagi_tools_github_search_repo.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.722918Z
