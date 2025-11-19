# tests/unit_tests/tools/github/test_fetch_pull_request.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/github/test_fetch_pull_request.py`
- **Type**: .py
- **Size**: 2,229 bytes
- **Lines**: 59
- **Words**: ~147
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import patch, Mock
from pydantic import ValidationError

from superagi.tools.github.fetch_pull_request import GithubFetchPullRequest, GithubFetchPullRequestSchema


@pytest.fixture
def mock_github_helper():
    with patch('superagi.tools.github.fetch_pull_request.GithubHelper') as MockGithubHelper:
        yield MockGithubHelper


@pytest.fixture
def tool(mock_github_helper):
    tool = GithubFetchPullRequest()
    tool.toolkit_config = Mock()
    tool.toolkit_config.side_effect = ['dummy_token', 'dummy_username']
    mock_github_helper_instance = mock_github_helper.return_value
    mock_github_helper_instance.get_pull_requests_created_in_last_x_seconds.return_value = ['url1', 'url2']
    return tool


def test_execute(tool, mock_github_helper):
    mock_github_helper_instance = mock_github_helper.return_value

    # Execute the method
    result = tool._execute('repo_name', 'repo_owner', 86400)

    # Verify results
    assert result == "Pull requests: ['url1', 'url2']"
    mock_github_helper_instance.get_pull_requests_created_in_last_x_seconds.assert_called_once_with('repo_owner',
                                                                                                    'repo_name', 86400)


def test_schema_validation():
    # Valid data
    valid_data = {'repository_name': 'repo', 'repository_owner': 'owner', 'time_in_seconds': 86400}
    GithubFetchPullRequestSchema(**valid_data)

    # Invalid data
    invalid_data = {'repository_name': 'repo', 'repository_owner': 'owner', 'time_in_seconds': 'string'}
    with pytest.raises(ValidationError):
        GithubFetchPullRequestSchema(**invalid_data)


def test_execute_error(mock_github_helper):
    tool = GithubFetchPullRequest()
    tool.toolkit_config = Mock()
    tool.toolkit_config.side_effect = ['dummy_token', 'dummy_username']
    mock_github_helper_instance = mock_github_helper.return_value
    mock_github_helper_instance.get_pull_requests_created_in_last_x_seconds.side_effect = Exception('An error occurred')

    # Execute the method
    result = tool._execute('repo_name', 'repo_owner', 86400)

    # Verify results
    assert result == 'Error: Unable to fetch pull requests An error occurred'

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **5** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import patch, Mock
from pydantic import ValidationError

from superagi.tools.github.fetch_pull_request import GithubFetchPullRequest, GithubFetchPullRequestSchema`

### Functions

#### `mock_github_helper()` (line 9)

No docstring

#### `tool(mock_github_helper)` (line 15)

No docstring

#### `test_execute(tool, mock_github_helper)` (line 24)

No docstring

#### `test_schema_validation()` (line 36)

No docstring

#### `test_execute_error(mock_github_helper)` (line 47)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.github.test_fetch_pull_request import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/github/fetch_pull_request.py](../superagi_tools_github_fetch_pull_request.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.731646Z
