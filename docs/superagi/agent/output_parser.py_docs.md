# superagi/agent/output_parser.py - Documentation

## File Metadata
- **Path**: `superagi/agent/output_parser.py`
- **Type**: .py
- **Size**: 2,548 bytes
- **Lines**: 71
- **Words**: ~213
- **Last Modified**: See git history

---

## Original Source Code

```python
import json
from abc import ABC, abstractmethod
from typing import Dict, NamedTuple, List
import re
import ast
import json
from superagi.helper.json_cleaner import JsonCleaner
from superagi.lib.logger import logger


class AgentGPTAction(NamedTuple):
    name: str
    args: Dict


class AgentTasks(NamedTuple):
    tasks: List[str] = []
    error: str = ""


class BaseOutputParser(ABC):
    @abstractmethod
    def parse(self, text: str) -> AgentGPTAction:
        """Return AgentGPTAction"""


class AgentSchemaOutputParser(BaseOutputParser):
    """Parses the output from the agent schema"""
    def parse(self, response: str) -> AgentGPTAction:
        if response.startswith("```") and response.endswith("```"):
            response = "```".join(response.split("```")[1:-1])
        response = JsonCleaner.extract_json_section(response)
        # ast throws error if true/false params passed in json
        response = JsonCleaner.clean_boolean(response)

        # OpenAI returns `str(content_dict)`, literal_eval reverses this
        try:
            logger.debug("AgentSchemaOutputParser: ", response)
            response_obj = ast.literal_eval(response)
            args = response_obj['tool']['args'] if 'args' in response_obj['tool'] else {}
            return AgentGPTAction(
                name=response_obj['tool']['name'],
                args=args,
            )
        except BaseException as e:
            logger.info(f"AgentSchemaOutputParser: Error parsing JSON response {e}")
            raise e


class AgentSchemaToolOutputParser(BaseOutputParser):
    """Parses the output from the agent schema for the tool"""
    def parse(self, response: str) -> AgentGPTAction:
        if response.startswith("```") and response.endswith("```"):
            response = "```".join(response.split("```")[1:-1])
        response = JsonCleaner.extract_json_section(response)
        # ast throws error if true/false params passed in json
        response = JsonCleaner.clean_boolean(response)

        # OpenAI returns `str(content_dict)`, literal_eval reverses this
        try:
            logger.debug("AgentSchemaOutputParser: ", response)
            response_obj = ast.literal_eval(response)
            args = response_obj['args'] if 'args' in response_obj else {}
            return AgentGPTAction(
                name=response_obj['name'],
                args=args,
            )
        except BaseException as e:
            logger.info(f"AgentSchemaToolOutputParser: Error parsing JSON response {e}")
            raise e

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **5** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json
from abc import ABC, abstractmethod
from typing import Dict, NamedTuple, List
import re
import ast
import json
from superagi.helper.json_cleaner import JsonCleaner
from superagi.lib.logger import logger


class AgentGPTAction`

### Classes

#### `AgentGPTAction` (line 11)

No docstring

#### `AgentTasks` (line 16)

No docstring

#### `BaseOutputParser` (line 21)

No docstring

#### `AgentSchemaOutputParser` (line 27)

Parses the output from the agent schema

#### `AgentSchemaToolOutputParser` (line 50)

Parses the output from the agent schema for the tool

### Functions

#### `parse(self, text: str)` (line 23)

Return AgentGPTAction

#### `parse(self, response: str)` (line 29)

No docstring

#### `parse(self, response: str)` (line 52)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.agent.output_parser import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Uses `eval()` or `exec()` which can be a security risk if used with untrusted input.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/helper/json_cleaner.py](../superagi_helper_json_cleaner.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.380900Z
