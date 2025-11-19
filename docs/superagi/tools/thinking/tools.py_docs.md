# superagi/tools/thinking/tools.py - Documentation

## File Metadata
- **Path**: `superagi/tools/thinking/tools.py`
- **Type**: .py
- **Size**: 3,087 bytes
- **Lines**: 75
- **Words**: ~242
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type, Optional, List

from pydantic import BaseModel, Field

from superagi.agent.agent_prompt_builder import AgentPromptBuilder
from superagi.helper.error_handler import ErrorHandler
from superagi.helper.prompt_reader import PromptReader
from superagi.lib.logger import logger
from superagi.llms.base_llm import BaseLlm
from superagi.models.agent_execution import AgentExecution
from superagi.models.agent_execution_feed import AgentExecutionFeed
from superagi.tools.base_tool import BaseTool
from superagi.tools.tool_response_query_manager import ToolResponseQueryManager


class ThinkingSchema(BaseModel):
    task_description: str = Field(
        ...,
        description="Task description which needs reasoning.",
    )

class ThinkingTool(BaseTool):
    """
    Thinking tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
        llm: LLM used for thinking.
    """
    llm: Optional[BaseLlm] = None
    name = "ThinkingTool"
    description = (
        "Intelligent problem-solving assistant that comprehends tasks, identifies key variables, and makes efficient decisions, all while providing detailed, self-driven reasoning for its choices. Do not assume anything, take the details from given data only."
    )
    args_schema: Type[ThinkingSchema] = ThinkingSchema
    goals: List[str] = []
    agent_execution_id:int=None
    agent_id:int = None
    permission_required: bool = False
    tool_response_manager: Optional[ToolResponseQueryManager] = None

    class Config:
        arbitrary_types_allowed = True


    def _execute(self, task_description: str):
        """
        Execute the Thinking tool.

        Args:
            task_description : The task description.

        Returns:
            Thought process of llm for the task
        """
        try:
            prompt = PromptReader.read_tools_prompt(__file__, "thinking.txt")
            prompt = prompt.replace("{goals}", AgentPromptBuilder.add_list_items_to_string(self.goals))
            prompt = prompt.replace("{task_description}", task_description)
            last_tool_response = self.tool_response_manager.get_last_response()
            prompt = prompt.replace("{last_tool_response}", last_tool_response)
            metadata = {"agent_execution_id":self.agent_execution_id}
            relevant_tool_response = self.tool_response_manager.get_relevant_response(query=task_description,metadata=metadata)
            prompt = prompt.replace("{relevant_tool_response}",relevant_tool_response)
            messages = [{"role": "system", "content": prompt}]
            result = self.llm.chat_completion(messages, max_tokens=self.max_token_limit)
            
            if 'error' in result and result['message'] is not None:
                ErrorHandler.handle_openai_errors(self.toolkit_config.session, self.agent_id, self.agent_execution_id, result['message'])
            return result["content"]
        except Exception as e:
            logger.error(e)
            return f"Error generating text: {e}"
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **1** function(s)
- **11** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type, Optional, List`
- `from pydantic import BaseModel, Field`
- `from superagi.agent.agent_prompt_builder import AgentPromptBuilder`
- `from superagi.helper.error_handler import ErrorHandler`
- `from superagi.helper.prompt_reader import PromptReader`
- `from superagi.lib.logger import logger`
- `from superagi.llms.base_llm import BaseLlm`
- `from superagi.models.agent_execution import AgentExecution`
- `from superagi.models.agent_execution_feed import AgentExecutionFeed`
- `from superagi.tools.base_tool import BaseTool`
- `from superagi.tools.tool_response_query_manager import ToolResponseQueryManager`

### Classes

#### `ThinkingSchema` (line 16)

No docstring

#### `ThinkingTool` (line 22)

Thinking tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
        llm: LLM used for thinking.

#### `Config` (line 44)

No docstring

### Functions

#### `_execute(self, task_description: str)` (line 48)

Execute the Thinking tool.

        Args:
            task_description : The task description.

        Returns:
            Thought process of llm for the task

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.thinking.tools import ClassName, function_name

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
- [superagi/models/agent_execution_feed.py](../superagi_models_agent_execution_feed.py_docs.md)
- [superagi/helper/error_handler.py](../superagi_helper_error_handler.py_docs.md)
- [superagi/helper/prompt_reader.py](../superagi_helper_prompt_reader.py_docs.md)
- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/agent/agent_prompt_builder.py](../superagi_agent_agent_prompt_builder.py_docs.md)
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.236908Z
