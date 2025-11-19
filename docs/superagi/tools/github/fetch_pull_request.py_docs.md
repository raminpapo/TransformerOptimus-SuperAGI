# superagi/tools/github/fetch_pull_request.py - Documentation

## File Metadata
- **Path**: `superagi/tools/github/fetch_pull_request.py`
- **Type**: .py
- **Size**: 2,361 bytes
- **Lines**: 67
- **Words**: ~210
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type, Optional

from pydantic import BaseModel, Field

from superagi.helper.github_helper import GithubHelper
from superagi.llms.base_llm import BaseLlm
from superagi.tools.base_tool import BaseTool


class GithubFetchPullRequestSchema(BaseModel):
    repository_name: str = Field(
        ...,
        description="Repository name in which file hase to be added",
    )
    repository_owner: str = Field(
        ...,
        description="Owner of the github repository",
    )
    time_in_seconds: int = Field(
        ...,
        description="Gets pull requests from last `time_in_seconds` seconds",
    )


class GithubFetchPullRequest(BaseTool):
    """
    Fetch pull request tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
        agent_id: The agent id.
        agent_execution_id: The agent execution id.
    """
    llm: Optional[BaseLlm] = None
    name: str = "Github Fetch Pull Requests"
    args_schema: Type[BaseModel] = GithubFetchPullRequestSchema
    description: str = "Fetch pull requests from github"
    agent_id: int = None
    agent_execution_id: int = None

    def _execute(self, repository_name: str, repository_owner: str, time_in_seconds: int = 86400) -> str:
        """
        Execute the add file tool.

        Args:
            repository_name: The name of the repository to add file to.
            repository_owner: Owner of the GitHub repository.
            time_in_seconds: Gets pull requests from last `time_in_seconds` seconds

        Returns:
            List of all pull request ids
        """
        try:
            github_access_token = self.get_tool_config("GITHUB_ACCESS_TOKEN")
            github_username = self.get_tool_config("GITHUB_USERNAME")
            github_helper = GithubHelper(github_access_token, github_username)

            pull_request_urls = github_helper.get_pull_requests_created_in_last_x_seconds(repository_owner,
                                                                                          repository_name,
                                                                                          time_in_seconds)

            return "Pull requests: " + str(pull_request_urls)
        except Exception as err:
            return f"Error: Unable to fetch pull requests {err}"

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

- `from typing import Type, Optional`
- `from pydantic import BaseModel, Field`
- `from superagi.helper.github_helper import GithubHelper`
- `from superagi.llms.base_llm import BaseLlm`
- `from superagi.tools.base_tool import BaseTool`

### Classes

#### `GithubFetchPullRequestSchema` (line 10)

No docstring

#### `GithubFetchPullRequest` (line 25)

Fetch pull request tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
        agent_id: The agent id.
        agent_execution_

### Functions

#### `_execute(self, repository_name: str, repository_owner: str, time_in_seconds: int = 86400)` (line 43)

Execute the add file tool.

        Args:
            repository_name: The name of the repository to add file to.
            repository_owner: Owner of the GitHub repository.
            time_in_seco

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.github.fetch_pull_request import ClassName, function_name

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
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.271322Z
