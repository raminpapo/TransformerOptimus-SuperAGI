# superagi/tools/github/add_file.py - Documentation

## File Metadata
- **Path**: `superagi/tools/github/add_file.py`
- **Type**: .py
- **Size**: 3,679 bytes
- **Lines**: 91
- **Words**: ~352
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type

from pydantic import BaseModel, Field

from superagi.helper.github_helper import GithubHelper
from superagi.tools.base_tool import BaseTool


class GithubAddFileSchema(BaseModel):
    # """Input for CopyFileTool."""
    repository_name: str = Field(
        ...,
        description="Repository name in which file hase to be added",
    )
    base_branch: str = Field(
        ...,
        description="branch to interact with",
    )
    file_name: str = Field(
        ...,
        description="file name to be added to repository",
    )
    folder_path: str = Field(
        ...,
        description="folder path for the file to be stored",
    )
    commit_message: str = Field(
        ...,
        description="clear description of the contents of file",
    )
    repository_owner: str = Field(
        ...,
        description="Owner of the github repository",
    )


class GithubAddFileTool(BaseTool):
    """
    Add File tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    name: str = "Github Add File"
    args_schema: Type[BaseModel] = GithubAddFileSchema
    description: str = "Add a file or folder to a particular github repository"
    agent_id: int = None
    agent_execution_id: int = None

    def _execute(self, repository_name: str, base_branch: str, commit_message: str, repository_owner: str,
                 file_name='.gitkeep', folder_path=None) -> str:
        """
        Execute the add file tool.

        Args:
            repository_name : The name of the repository to add file to.
            base_branch : The branch to interact with.
            commit_message : Clear description of the contents of file.
            repository_owner : Owner of the GitHub repository.
            file_name : The name of the file to add.
            folder_path : The path of the folder to add the file to.

        Returns:
            Pull request success message if pull request is created successfully else error message.
        """
        session = self.toolkit_config.session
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
            file_response = github_helper.add_file(repository_owner, repository_name, file_name, folder_path,
                                                   head_branch, base_branch, headers, commit_message, self.agent_id, self.agent_execution_id, session)
            pr_response = github_helper.create_pull_request(repository_owner, repository_name, head_branch, base_branch,
                                                            headers)
            if (pr_response == 201 or pr_response == 422) and (file_response == 201 or file_response == 422):
                return "Pull request to add file/folder has been created"
            else:
                return "Error while adding file."
        except Exception as err:
            return f"Error: Unable to add file/folder to repository {err}"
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

#### `GithubAddFileSchema` (line 9)

No docstring

#### `GithubAddFileTool` (line 37)

Add File tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

### Functions

#### `_execute(self, repository_name: str, base_branch: str, commit_message: str, repository_owner: str,
                 file_name='.gitkeep', folder_path=None)` (line 52)

Execute the add file tool.

        Args:
            repository_name : The name of the repository to add file to.
            base_branch : The branch to interact with.
            commit_message : C

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.github.add_file import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.264970Z
