# superagi/helper/prompt_reader.py - Documentation

## File Metadata
- **Path**: `superagi/helper/prompt_reader.py`
- **Type**: .py
- **Size**: 856 bytes
- **Lines**: 28
- **Words**: ~72
- **Last Modified**: See git history

---

## Original Source Code

```python
from pathlib import Path


class PromptReader:
    @staticmethod
    def read_tools_prompt(current_file: str, prompt_file: str) -> str:
        file_path = str(Path(current_file).resolve().parent) + "/prompts/" + prompt_file
        try:
            f = open(file_path, "r")
            file_content = f.read()
            f.close()
        except FileNotFoundError as e:
            print(e.__str__())
            raise e
        return file_content

    @staticmethod
    def read_agent_prompt(current_file: str, prompt_file: str) -> str:
        file_path = str(Path(current_file).resolve().parent) + "/prompts/" + prompt_file
        try:
            f = open(file_path, "r")
            file_content = f.read()
            f.close()
        except FileNotFoundError as e:
            print(e.__str__())
            raise e
        return file_content

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from pathlib import Path`

### Classes

#### `PromptReader` (line 4)

No docstring

### Functions

#### `read_tools_prompt(current_file: str, prompt_file: str)` (line 6)

No docstring

#### `read_agent_prompt(current_file: str, prompt_file: str)` (line 18)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.prompt_reader import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.337469Z
