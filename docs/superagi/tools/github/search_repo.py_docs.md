# superagi/tools/github/search_repo.py - Documentation

## File Metadata
- **Path**: `superagi/tools/github/search_repo.py`
- **Type**: .py
- **Size**: 2,011 bytes
- **Lines**: 63
- **Words**: ~208
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import BaseModel, Field
from superagi.helper.github_helper import GithubHelper
from superagi.tools.base_tool import BaseTool


class GithubSearchRepoSchema(BaseModel):
    repository_name: str = Field(
        ...,
        description="Repository name in which we have to search",
    )
    repository_owner: str = Field(
        ...,
        description="Owner of the github repository",
    )
    file_name: str = Field(
        ...,
        description="Name of the file we need to fetch from the repository",
    )
    folder_path: str = Field(
        ...,
        description="folder path in which file is present",
    )


class GithubRepoSearchTool(BaseTool):
    """
    Search File tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name = "GithubRepo Search"
    description = (
        "Search for a file inside a Github repository"
    )
    args_schema: Type[GithubSearchRepoSchema] = GithubSearchRepoSchema

    def _execute(self, repository_owner: str, repository_name: str, file_name: str, folder_path=None) -> str:
        """
        Execute the search file tool.

        Args:
            repository_owner : The owner of the repository to search file in.
            repository_name : The name of the repository to search file in.
            file_name : The name of the file to search.
            folder_path : The path of the folder to search the file in.

        Returns:
            The content of the github file.
        """
        github_access_token = self.get_tool_config("GITHUB_ACCESS_TOKEN")
        github_username = self.get_tool_config("GITHUB_USERNAME")
        github_repo_search = GithubHelper(github_access_token, github_username)
        try:
            content = github_repo_search.get_content_in_file(repository_owner, repository_name, file_name, folder_path)
            return content
        except:
            return "File not found"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type`
- `from pydantic import BaseModel, Field`
- `from superagi.helper.github_helper import GithubHelper`
- `from superagi.tools.base_tool import BaseTool`

### Classes

#### `GithubSearchRepoSchema` (line 8)

No docstring

#### `GithubRepoSearchTool` (line 27)

Search File tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, repository_owner: str, repository_name: str, file_name: str, folder_path=None)` (line 42)

Execute the search file tool.

        Args:
            repository_owner : The owner of the repository to search file in.
            repository_name : The name of the repository to search file in.
 

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.github.search_repo import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/github_helper.py](../superagi_helper_github_helper.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.266762Z
