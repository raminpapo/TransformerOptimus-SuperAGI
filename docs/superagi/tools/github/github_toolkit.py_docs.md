# superagi/tools/github/github_toolkit.py - Documentation

## File Metadata
- **Path**: `superagi/tools/github/github_toolkit.py`
- **Type**: .py
- **Size**: 1,212 bytes
- **Lines**: 27
- **Words**: ~86
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import ABC
from typing import List
from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration
from superagi.tools.github.add_file import GithubAddFileTool
from superagi.tools.github.delete_file import GithubDeleteFileTool
from superagi.tools.github.fetch_pull_request import GithubFetchPullRequest
from superagi.tools.github.search_repo import GithubRepoSearchTool
from superagi.tools.github.review_pull_request import GithubReviewPullRequest
from superagi.types.key_type import ToolConfigKeyType


class GitHubToolkit(BaseToolkit, ABC):
    name: str = "GitHub Toolkit"
    description: str = "GitHub Tool Kit contains all github related to tool"

    def get_tools(self) -> List[BaseTool]:
        return [GithubAddFileTool(), GithubDeleteFileTool(), GithubRepoSearchTool(), GithubReviewPullRequest(),
                GithubFetchPullRequest()]

    def get_env_keys(self) -> List[ToolConfiguration]:
        return [
            ToolConfiguration(key="GITHUB_ACCESS_TOKEN", key_type=ToolConfigKeyType.STRING, is_required= True, is_secret = True),
            ToolConfiguration(key="GITHUB_USERNAME", key_type=ToolConfigKeyType.STRING, is_required=True, is_secret=False)
        ]



```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **9** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import ABC`
- `from typing import List`
- `from superagi.tools.base_tool import BaseTool, BaseToolkit, ToolConfiguration`
- `from superagi.tools.github.add_file import GithubAddFileTool`
- `from superagi.tools.github.delete_file import GithubDeleteFileTool`
- `from superagi.tools.github.fetch_pull_request import GithubFetchPullRequest`
- `from superagi.tools.github.search_repo import GithubRepoSearchTool`
- `from superagi.tools.github.review_pull_request import GithubReviewPullRequest`
- `from superagi.types.key_type import ToolConfigKeyType`

### Classes

#### `GitHubToolkit` (line 12)

No docstring

### Functions

#### `get_tools(self)` (line 16)

No docstring

#### `get_env_keys(self)` (line 20)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.github.github_toolkit import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/github/fetch_pull_request.py](../superagi_tools_github_fetch_pull_request.py_docs.md)
- [superagi/tools/github/review_pull_request.py](../superagi_tools_github_review_pull_request.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)
- [superagi/tools/github/delete_file.py](../superagi_tools_github_delete_file.py_docs.md)
- [superagi/tools/github/search_repo.py](../superagi_tools_github_search_repo.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/tools/github/add_file.py](../superagi_tools_github_add_file.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.273479Z
