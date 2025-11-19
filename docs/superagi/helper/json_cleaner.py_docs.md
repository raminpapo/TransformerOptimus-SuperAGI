# superagi/helper/json_cleaner.py - Documentation

## File Metadata
- **Path**: `superagi/helper/json_cleaner.py`
- **Type**: .py
- **Size**: 3,113 bytes
- **Lines**: 108
- **Words**: ~289
- **Last Modified**: See git history

---

## Original Source Code

```python
import json
import re
from superagi.lib.logger import logger

import json5


class JsonCleaner:

    @classmethod
    def clean_boolean(cls, input_str: str = ""):
        """
        Clean the boolean values in the given string.

        Args:
            input_str (str): The string from which the json section is to be extracted.

        Returns:
            str: The extracted json section.
        """
        input_str = re.sub(r':\s*false', ': False', input_str)
        input_str = re.sub(r':\s*true', ': True', input_str)
        return input_str


    @classmethod
    def extract_json_section(cls, input_str: str = ""):
        """
        Extract the json section from the given string.

        Args:
            input_str (str): The string from which the json section is to be extracted.

        Returns:
            str: The extracted json section.
        """
        try:
            first_brace_index = input_str.index("{")
            final_json = input_str[first_brace_index:]
            last_brace_index = final_json.rindex("}")
            final_json = final_json[: last_brace_index + 1]
            return final_json
        except ValueError:
            pass
        return input_str

    @classmethod
    def extract_json_array_section(cls, input_str: str = ""):
        """
        Extract the json section from the given string.

        Args:
            input_str (str): The string from which the json section is to be extracted.

        Returns:
            str: The extracted json section.
        """
        try:
            first_brace_index = input_str.index("[")
            final_json = input_str[first_brace_index:]
            last_brace_index = final_json.rindex("]")
            final_json = final_json[: last_brace_index + 1]
            return final_json
        except ValueError:
            pass
        return input_str

    @classmethod
    def remove_escape_sequences(cls, string):
        """
        Remove escape sequences from the given string.

        Args:
            string (str): The string from which the escape sequences are to be removed.

        Returns:
            str: The string with escape sequences removed.
        """
        return string.encode('utf-8').decode('unicode_escape').encode('raw_unicode_escape').decode('utf-8')

    @classmethod
    def balance_braces(cls, json_string: str) -> str:
        """
        Balance the braces in the given json string.

        Args:
            json_string (str): The json string to be processed.

        Returns:
            str: The json string with balanced braces.
        """
        open_braces_count = json_string.count('{')
        closed_braces_count = json_string.count('}')

        while closed_braces_count > open_braces_count:
            json_string = json_string.rstrip("}")
            closed_braces_count -= 1

        open_braces_count = json_string.count('{')
        closed_braces_count = json_string.count('}')

        if open_braces_count > closed_braces_count:
            json_string += '}' * (open_braces_count - closed_braces_count)

        return json_string



```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **5** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json
import re
from superagi.lib.logger import logger

import json5


class JsonCleaner`

### Classes

#### `JsonCleaner` (line 8)

No docstring

### Functions

#### `clean_boolean(cls, input_str: str = "")` (line 11)

Clean the boolean values in the given string.

        Args:
            input_str (str): The string from which the json section is to be extracted.

        Returns:
            str: The extracted js

#### `extract_json_section(cls, input_str: str = "")` (line 27)

Extract the json section from the given string.

        Args:
            input_str (str): The string from which the json section is to be extracted.

        Returns:
            str: The extracted 

#### `extract_json_array_section(cls, input_str: str = "")` (line 48)

Extract the json section from the given string.

        Args:
            input_str (str): The string from which the json section is to be extracted.

        Returns:
            str: The extracted 

#### `remove_escape_sequences(cls, string)` (line 69)

Remove escape sequences from the given string.

        Args:
            string (str): The string from which the escape sequences are to be removed.

        Returns:
            str: The string with

#### `balance_braces(cls, json_string: str)` (line 82)

Balance the braces in the given json string.

        Args:
            json_string (str): The json string to be processed.

        Returns:
            str: The json string with balanced braces.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.json_cleaner import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.304964Z
