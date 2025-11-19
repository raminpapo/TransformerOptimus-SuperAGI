# superagi/agent/agent_prompt_template.py - Documentation

## File Metadata
- **Path**: `superagi/agent/agent_prompt_template.py`
- **Type**: .py
- **Size**: 2,473 bytes
- **Lines**: 60
- **Words**: ~171
- **Last Modified**: See git history

---

## Original Source Code

```python
import re

from pydantic.types import List

from superagi.helper.prompt_reader import PromptReader

FINISH_NAME = "finish"


class AgentPromptTemplate:

    @staticmethod
    def add_list_items_to_string(items: List[str]) -> str:
        list_string = ""
        for i, item in enumerate(items):
            list_string += f"{i + 1}. {item}\n"
        return list_string

    @classmethod
    def clean_prompt(cls, prompt):
        prompt = re.sub('[ \t]+', ' ', prompt)
        return prompt.strip()

    @classmethod
    def get_super_agi_single_prompt(cls):
        super_agi_prompt = PromptReader.read_agent_prompt(__file__, "superagi.txt")

        return {"prompt": super_agi_prompt, "variables": ["goals", "instructions", "constraints", "tools"]}

    @classmethod
    def start_task_based(cls):
        super_agi_prompt = PromptReader.read_agent_prompt(__file__, "initialize_tasks.txt")

        return {"prompt": AgentPromptTemplate.clean_prompt(super_agi_prompt), "variables": ["goals", "instructions"]}
        # super_agi_prompt = super_agi_prompt.replace("{goals}", AgentPromptBuilder.add_list_items_to_string(goals))

    @classmethod
    def analyse_task(cls):
        constraints = [
            'Exclusively use the tools listed in double quotes e.g. "tool name"'
        ]
        super_agi_prompt = PromptReader.read_agent_prompt(__file__, "analyse_task.txt")
        super_agi_prompt = AgentPromptTemplate.clean_prompt(super_agi_prompt) \
            .replace("{constraints}", AgentPromptTemplate.add_list_items_to_string(constraints))
        return {"prompt": super_agi_prompt, "variables": ["goals", "instructions", "tools", "current_task"]}

    @classmethod
    def create_tasks(cls):
        # just executed task `{last_task}` and got the result `{last_task_result}`
        super_agi_prompt = PromptReader.read_agent_prompt(__file__, "create_tasks.txt")
        return {"prompt": AgentPromptTemplate.clean_prompt(super_agi_prompt),
                "variables": ["goals", "instructions", "last_task", "last_task_result", "pending_tasks"]}

    @classmethod
    def prioritize_tasks(cls):
        # just executed task `{last_task}` and got the result `{last_task_result}`
        super_agi_prompt = PromptReader.read_agent_prompt(__file__, "prioritize_tasks.txt")
        return {"prompt": AgentPromptTemplate.clean_prompt(super_agi_prompt),
                "variables": ["goals", "instructions", "last_task", "last_task_result", "pending_tasks"]}

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **7** function(s)
- **1** import statement(s)
- **1** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import re

from pydantic.types import List

from superagi.helper.prompt_reader import PromptReader

FINISH_NAME`

### Classes

#### `AgentPromptTemplate` (line 10)

No docstring

### Functions

#### `add_list_items_to_string(items: List[str])` (line 13)

No docstring

#### `clean_prompt(cls, prompt)` (line 20)

No docstring

#### `get_super_agi_single_prompt(cls)` (line 25)

No docstring

#### `start_task_based(cls)` (line 31)

No docstring

#### `analyse_task(cls)` (line 38)

No docstring

#### `create_tasks(cls)` (line 48)

No docstring

#### `prioritize_tasks(cls)` (line 55)

No docstring

### Constants

- `FINISH_NAME` = `"finish"` (line 7)

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.agent.agent_prompt_template import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/prompt_reader.py](../superagi_helper_prompt_reader.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.406392Z
