# superagi/tools/code/write_test.py - Documentation

## File Metadata
- **Path**: `superagi/tools/code/write_test.py`
- **Type**: .py
- **Size**: 5,013 bytes
- **Lines**: 121
- **Words**: ~438
- **Last Modified**: See git history

---

## Original Source Code

```python
import re
from typing import Type, Optional, List

from pydantic import BaseModel, Field

from superagi.agent.agent_prompt_builder import AgentPromptBuilder
from superagi.helper.error_handler import ErrorHandler
from superagi.helper.prompt_reader import PromptReader
from superagi.helper.token_counter import TokenCounter
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent_execution_feed import AgentExecutionFeed
from superagi.resource_manager.file_manager import FileManager
from superagi.tools.base_tool import BaseTool
from superagi.tools.tool_response_query_manager import ToolResponseQueryManager
from superagi.models.agent import Agent

class WriteTestSchema(BaseModel):
    test_description: str = Field(
        ...,
        description="Description of the testing task",
    )
    test_file_name: str = Field(
        ...,
        description="Name of the file to write. Only include the file name. Don't include path."
    )


class WriteTestTool(BaseTool):
    """
    Used to generate unit tests based on the specification.

    Attributes:
        llm: LLM used for test generation.
        name : The name of tool.
        description : The description of tool.
        args_schema : The args schema.
        goals : The goals.
        resource_manager: Manages the file resources
    """
    llm: Optional[BaseLlm] = None
    agent_id: int = None
    agent_execution_id: int = None
    name = "WriteTestTool"
    description = (
        "You are a super smart developer using Test Driven Development to write tests according to a specification.\n"
        "Please generate tests based on the above specification. The tests should be as simple as possible, "
        "but still cover all the functionality.\n"
        "Write it in the file"
    )
    args_schema: Type[WriteTestSchema] = WriteTestSchema
    goals: List[str] = []
    resource_manager: Optional[FileManager] = None
    tool_response_manager: Optional[ToolResponseQueryManager] = None

    class Config:
        arbitrary_types_allowed = True

    def _execute(self, test_description: str, test_file_name: str) -> str:
        """
        Execute the write_test tool.

        Args:
            test_description : The specification description.
            test_file_name: The name of the file where the generated tests will be saved.

        Returns:
            Generated unit tests or error message.
        """
        prompt = PromptReader.read_tools_prompt(__file__, "write_test.txt")
        prompt = prompt.replace("{goals}", AgentPromptBuilder.add_list_items_to_string(self.goals))
        prompt = prompt.replace("{test_description}", test_description)

        spec_response = self.tool_response_manager.get_last_response("WriteSpecTool")
        if spec_response != "":
            prompt = prompt.replace("{spec}",
                                    "Please generate unit tests based on the following specification description:\n" + spec_response)
        else:
            spec_response = self.tool_response_manager.get_last_response()
            if spec_response != "":
                prompt = prompt.replace("{spec}",
                                        "Please generate unit tests based on the following specification description:\n" + spec_response)

        messages = [{"role": "system", "content": prompt}]
        logger.info(prompt)

        organisation = Agent.find_org_by_agent_id(self.toolkit_config.session, agent_id=self.agent_id)
        total_tokens = TokenCounter.count_message_tokens(messages, self.llm.get_model())
        token_limit = TokenCounter(session=self.toolkit_config.session, organisation_id=organisation.id).token_limit(self.llm.get_model())

        result = self.llm.chat_completion(messages, max_tokens=(token_limit - total_tokens - 100))
        
        if 'error' in result and result['message'] is not None:
            ErrorHandler.handle_openai_errors(self.toolkit_config.session, self.agent_id, self.agent_execution_id, result['message'])

        regex = r"(\S+?)\n```\S*\n(.+?)```"
        matches = re.finditer(regex, result["content"], re.DOTALL)

        file_names = []
        # Save each file

        for match in matches:
            # Get the filename
            file_name = re.sub(r'[<>"|?*]', "", match.group(1))
            code = match.group(2)
            if not file_name.strip():
                continue

            file_names.append(file_name)
            save_result = self.resource_manager.write_file(file_name, code)
            if save_result.startswith("Error"):
                return save_result

        # Save the tests to a file
        # save_result = self.resource_manager.write_file(test_file_name, code_content)
        if not result["content"].startswith("Error"):
            return result["content"] + " \n Tests generated and saved successfully in " + test_file_name
        else:
            return save_result

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import re
from typing import Type, Optional, List

from pydantic import BaseModel, Field

from superagi.agent.agent_prompt_builder import AgentPromptBuilder
from superagi.helper.error_handler import ErrorHandler
from superagi.helper.prompt_reader import PromptReader
from superagi.helper.token_counter import TokenCounter
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent_execution_feed import AgentExecutionFeed
from superagi.resource_manager.file_manager import FileManager
from superagi.tools.base_tool import BaseTool
from superagi.tools.tool_response_query_manager import ToolResponseQueryManager
from superagi.models.agent import Agent

class WriteTestSchema`

### Classes

#### `WriteTestSchema` (line 19)

No docstring

#### `WriteTestTool` (line 30)

Used to generate unit tests based on the specification.

    Attributes:
        llm: LLM used for test generation.
        name : The name of tool.
        description : The description of tool.
    

#### `Config` (line 57)

No docstring

### Functions

#### `_execute(self, test_description: str, test_file_name: str)` (line 60)

Execute the write_test tool.

        Args:
            test_description : The specification description.
            test_file_name: The name of the file where the generated tests will be saved.

   

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.code.write_test import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/tools/tool_response_query_manager.py](../superagi_tools_tool_response_query_manager.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/agent_execution_feed.py](../superagi_models_agent_execution_feed.py_docs.md)
- [superagi/helper/error_handler.py](../superagi_helper_error_handler.py_docs.md)
- [superagi/helper/prompt_reader.py](../superagi_helper_prompt_reader.py_docs.md)
- [superagi/resource_manager/file_manager.py](../superagi_resource_manager_file_manager.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/helper/token_counter.py](../superagi_helper_token_counter.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.225663Z
