# superagi/agent/tool_executor.py - Documentation

## File Metadata
- **Path**: `superagi/agent/tool_executor.py`
- **Type**: .py
- **Size**: 3,123 bytes
- **Lines**: 74
- **Words**: ~273
- **Last Modified**: See git history

---

## Original Source Code

```python
from pydantic import ValidationError

from superagi.agent.common_types import ToolExecutorResponse
from superagi.apm.event_handler import EventHandler
from superagi.lib.logger import logger


class ToolExecutor:
    """Executes the tool with the given args."""
    FINISH = "finish"

    def __init__(self, organisation_id: int, agent_id: int, tools: list, agent_execution_id: int):
        self.organisation_id = organisation_id
        self.agent_id = agent_id
        self.tools = tools
        self.agent_execution_id = agent_execution_id

    def execute(self, session, tool_name, tool_args):
        """Executes the tool with the given args.

        Args:
            session (Session): The database session.
            tool_name (str): The name of the tool to execute.
            tool_args (dict): The arguments to pass to the tool.
        """
        tools = {t.name.lower().replace(" ", ""): t for t in self.tools}
        tool_name = tool_name.lower().replace(" ", "")
        if tool_name == ToolExecutor.FINISH or tool_name == "":
            logger.info("\nTask Finished :) \n")
            return ToolExecutorResponse(status="COMPLETE", result="")
        if tool_name in tools.keys():
            status = "SUCCESS"
            tool = tools[tool_name]
            retry = False
            EventHandler(session=session).create_event('tool_used', {'tool_name': tool.name, 'agent_execution_id': self.agent_execution_id}, self.agent_id,
                                                       self.organisation_id),
            try:
                parsed_args = self.clean_tool_args(tool_args)
                observation = tool.execute(parsed_args)
            except ValidationError as e:
                status = "ERROR"
                retry = True
                observation = (
                    f"Validation Error in args: {str(e)}, args: {tool_args}"
                )
            except Exception as e:
                status = "ERROR"
                retry = True
                observation = (
                    f"Error1: {str(e)}, {type(e).__name__}, args: {tool_args}"
                )
            output = ToolExecutorResponse(status=status, result=f"Tool {tool.name} returned: {observation}",
                                          retry=retry)
        elif tool_name == "ERROR":
            output = ToolExecutorResponse(status="ERROR", result=f"Error Tool Name: {tool_args}. ", retry=False)
        else:
            result = (
                f"Unknown tool '{tool_name}'. "
                f"Please refer to the 'TOOLS' list for available "
                f"tools and only respond in the specified JSON format."
            )
            output = ToolExecutorResponse(status="ERROR", result=result, retry=True)

        logger.info("Tool Response : " + str(output) + "\n")
        return output

    def clean_tool_args(self, args):
        parsed_args = {}
        for key in args.keys():
            parsed_args[key] = args[key]
            if type(args[key]) is dict and "value" in args[key]:
                parsed_args[key] = args[key]["value"]
        return parsed_args

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **3** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from pydantic import ValidationError`
- `from superagi.agent.common_types import ToolExecutorResponse`
- `from superagi.apm.event_handler import EventHandler`
- `from superagi.lib.logger import logger`

### Classes

#### `ToolExecutor` (line 8)

Executes the tool with the given args.

### Functions

#### `__init__(self, organisation_id: int, agent_id: int, tools: list, agent_execution_id: int)` (line 12)

No docstring

#### `execute(self, session, tool_name, tool_args)` (line 18)

Executes the tool with the given args.

        Args:
            session (Session): The database session.
            tool_name (str): The name of the tool to execute.
            tool_args (dict): T

#### `clean_tool_args(self, args)` (line 67)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.agent.tool_executor import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/agent/common_types.py](../superagi_agent_common_types.py_docs.md)
- [superagi/apm/event_handler.py](../superagi_apm_event_handler.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.391453Z
