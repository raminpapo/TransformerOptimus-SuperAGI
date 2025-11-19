# superagi/tools/code/write_spec.py - Documentation

## File Metadata
- **Path**: `superagi/tools/code/write_spec.py`
- **Type**: .py
- **Size**: 3,342 bytes
- **Lines**: 86
- **Words**: ~288
- **Last Modified**: See git history

---

## Original Source Code

```python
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
from superagi.models.agent import Agent

class WriteSpecSchema(BaseModel):
    task_description: str = Field(
        ...,
        description="Specification task description.",
    )

    spec_file_name: str = Field(
        ...,
        description="Name of the file to write. Only include the file name. Don't include path."
    )


class WriteSpecTool(BaseTool):
    """
    Used to generate program specification.

    Attributes:
        llm: LLM used for specification generation.
        name : The name of tool.
        description : The description of tool.
        args_schema : The args schema.
        goals : The goals.
        resource_manager: Manages the file resources
    """
    llm: Optional[BaseLlm] = None
    agent_id: int = None
    agent_execution_id: int = None
    name = "WriteSpecTool"
    description = (
        "A tool to write the spec of a program."
    )
    args_schema: Type[WriteSpecSchema] = WriteSpecSchema
    goals: List[str] = []
    resource_manager: Optional[FileManager] = None

    class Config:
        arbitrary_types_allowed = True

    def _execute(self, task_description: str, spec_file_name: str) -> str:
        """
        Execute the write_spec tool.

        Args:
            task_description : The task description.
            spec_file_name: The name of the file where the generated specification will be saved.

        Returns:
            Generated specification or error message.
        """
        prompt = PromptReader.read_tools_prompt(__file__, "write_spec.txt")
        prompt = prompt.replace("{goals}", AgentPromptBuilder.add_list_items_to_string(self.goals))
        prompt = prompt.replace("{task}", task_description)
        messages = [{"role": "system", "content": prompt}]

        organisation = Agent.find_org_by_agent_id(self.toolkit_config.session, agent_id=self.agent_id)
        total_tokens = TokenCounter.count_message_tokens(messages, self.llm.get_model())
        token_limit = TokenCounter(session=self.toolkit_config.session, organisation_id=organisation.id).token_limit(self.llm.get_model())

        result = self.llm.chat_completion(messages, max_tokens=(token_limit - total_tokens - 100))
        
        if 'error' in result and result['message'] is not None:
            ErrorHandler.handle_openai_errors(self.toolkit_config.session, self.agent_id, self.agent_execution_id, result['message'])

        # Save the specification to a file
        write_result = self.resource_manager.write_file(spec_file_name, result["content"])
        if not write_result.startswith("Error"):
            return result["content"] + "\nSpecification generated and saved successfully"
        else:
            return write_result

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **1** function(s)
- **13** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type, Optional, List`
- `from pydantic import BaseModel, Field`
- `from superagi.agent.agent_prompt_builder import AgentPromptBuilder`
- `from superagi.helper.error_handler import ErrorHandler`
- `from superagi.helper.prompt_reader import PromptReader`
- `from superagi.helper.token_counter import TokenCounter`
- `from superagi.lib.logger import logger`
- `from superagi.llms.base_llm import BaseLlm`
- `from superagi.models.agent_execution import AgentExecution`
- `from superagi.models.agent_execution_feed import AgentExecutionFeed`
- `from superagi.resource_manager.file_manager import FileManager`
- `from superagi.tools.base_tool import BaseTool`
- `from superagi.models.agent import Agent`

### Classes

#### `WriteSpecSchema` (line 17)

No docstring

#### `WriteSpecTool` (line 29)

Used to generate program specification.

    Attributes:
        llm: LLM used for specification generation.
        name : The name of tool.
        description : The description of tool.
        arg

#### `Config` (line 52)

No docstring

### Functions

#### `_execute(self, task_description: str, spec_file_name: str)` (line 55)

Execute the write_spec tool.

        Args:
            task_description : The task description.
            spec_file_name: The name of the file where the generated specification will be saved.

    

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.code.write_spec import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/agent_execution_feed.py](../superagi_models_agent_execution_feed.py_docs.md)
- [superagi/helper/error_handler.py](../superagi_helper_error_handler.py_docs.md)
- [superagi/helper/prompt_reader.py](../superagi_helper_prompt_reader.py_docs.md)
- [superagi/resource_manager/file_manager.py](../superagi_resource_manager_file_manager.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/helper/token_counter.py](../superagi_helper_token_counter.py_docs.md)
- [superagi/agent/agent_prompt_builder.py](../superagi_agent_agent_prompt_builder.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.213562Z
