# superagi/tools/github/delete_file.py - Documentation

## File Metadata
- **Path**: `superagi/tools/github/delete_file.py`
- **Type**: .py
- **Size**: 3,846 bytes
- **Lines**: 93
- **Words**: ~359
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import BaseModel, Field
from superagi.tools.base_tool import BaseTool
from superagi.helper.github_helper import GithubHelper
from superagi.lib.logger import logger


class GithubDeleteFileSchema(BaseModel):
    # """Input for CopyFileTool."""
    repository_name: str = Field(
        ...,
        description="Repository name in which file hase to be deleted",
    )
    base_branch: str = Field(
        ...,
        description="branch to interact with",
    )
    file_name: str = Field(
        ...,
        description="file name to be deleted in the repository",
    )
    folder_path: str = Field(
        ...,
        description="folder path in which file to be deleted is present",
    )
    commit_message: str = Field(
        ...,
        description="clear description of files that are being deleted",
    )
    repository_owner: str = Field(
        ...,
        description="Owner of the github repository",
    )


class GithubDeleteFileTool(BaseTool):
    """
    Delete File tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name: str = "Github Delete File"
    args_schema: Type[BaseModel] = GithubDeleteFileSchema
    description: str = "Delete a file or folder inside a particular github repository"

    def _execute(self, repository_name: str, base_branch: str, file_name: str, commit_message: str,
                 repository_owner: str, folder_path=None) -> str:
        """
        Execute the delete file tool.

        Args:
            repository_name : The name of the repository to delete file from.
            base_branch : The branch to interact with.
            file_name : The name of the file to delete.
            commit_message : Clear description of the contents of file.
            repository_owner : Owner of the GitHub repository.
            folder_path : The path of the folder to delete the file from.

        Returns:
            success message mentioning the pull request name for the delete file operation. or error message.
        """

        try:
            github_access_token = self.get_tool_config("GITHUB_ACCESS_TOKEN")
            github_username = self.get_tool_config("GITHUB_USERNAME")
            github_helper = GithubHelper(github_access_token, github_username)
            head_branch = 'new-file'
            headers = {
                "Authorization": f"token {github_access_token}" if github_access_token else None,
                "Content-Type": "application/vnd.github+json"
            }
            if repository_owner != github_username:
                fork_response = github_helper.make_fork(repository_owner, repository_name, base_branch, headers)
            branch_response = github_helper.create_branch(repository_name, base_branch, head_branch, headers)
            logger.info("branch_response", branch_response)
            if branch_response == 201 or branch_response == 422:
                github_helper.sync_branch(github_username, repository_name, base_branch, head_branch, headers)

            file_response = github_helper.delete_file(repository_name, file_name, folder_path, commit_message,
                                                      head_branch, headers)
            pr_response = github_helper.create_pull_request(repository_owner, repository_name, head_branch, base_branch,
                                                            headers)
            if (pr_response == 201 or pr_response == 422) and (file_response == 200):
                return f"Pull request to Delete {file_name} has been created"
            else:
                return "Error while deleting file"
        except Exception as err:
            return f"Error: Unable to delete file {file_name} in {repository_name} repository"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **1** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type`
- `from pydantic import BaseModel, Field`
- `from superagi.tools.base_tool import BaseTool`
- `from superagi.helper.github_helper import GithubHelper`
- `from superagi.lib.logger import logger`

### Classes

#### `GithubDeleteFileSchema` (line 9)

No docstring

#### `GithubDeleteFileTool` (line 37)

Delete File tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, repository_name: str, base_branch: str, file_name: str, commit_message: str,
                 repository_owner: str, folder_path=None)` (line 50)

Execute the delete file tool.

        Args:
            repository_name : The name of the repository to delete file from.
            base_branch : The branch to interact with.
            file_name 

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.github.delete_file import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/helper/github_helper.py](../superagi_helper_github_helper.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.261822Z
