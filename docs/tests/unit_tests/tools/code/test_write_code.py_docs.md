# tests/unit_tests/tools/code/test_write_code.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/code/test_write_code.py`
- **Type**: .py
- **Size**: 1,724 bytes
- **Lines**: 40
- **Words**: ~102
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import Mock

import pytest

from superagi.resource_manager.file_manager import FileManager
from superagi.tools.code.write_code import CodingTool
from superagi.tools.tool_response_query_manager import ToolResponseQueryManager
from unittest.mock import MagicMock


class MockBaseLlm:
    def chat_completion(self, messages, max_tokens):
        return {"content": "File1.py\n```python\nprint('Hello World')\n```\n\nFile2.py\n```python\nprint('Hello again')\n```"}

    def get_model(self):
        return "gpt-3.5-turbo"

class TestCodingTool:

    @pytest.fixture
    def tool(self):
        tool = CodingTool()
        tool.llm = MockBaseLlm()
        tool.resource_manager = Mock(spec=FileManager)
        tool.tool_response_manager = Mock(spec=ToolResponseQueryManager)
        mock_session = MagicMock(name="session")
        tool.toolkit_config.session = mock_session
        return tool

    def test_execute(self, tool):
        tool.resource_manager.write_file.return_value = "File write successful"
        tool.tool_response_manager.get_last_response.return_value = "Mocked Spec"

        response = tool._execute("Test spec description")
        assert response == "File1.py\n```python\nprint('Hello World')\n```\n\nFile2.py\n```python\nprint('Hello again')\n```\n Codes generated and saved successfully in File1.py, File2.py"

        tool.resource_manager.write_file.assert_any_call("README.md", 'File1.py\n')
        tool.resource_manager.write_file.assert_any_call("File1.py", "print('Hello World')\n")
        tool.resource_manager.write_file.assert_any_call("File2.py", "print('Hello again')\n")
        tool.tool_response_manager.get_last_response.assert_called_once_with("WriteSpecTool")
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **2** class(es)
- **4** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import Mock`
- `import pytest

from superagi.resource_manager.file_manager import FileManager
from superagi.tools.code.write_code import CodingTool
from superagi.tools.tool_response_query_manager import ToolResponseQueryManager
from unittest.mock import MagicMock


class MockBaseLlm`

### Classes

#### `MockBaseLlm` (line 11)

No docstring

#### `TestCodingTool` (line 18)

No docstring

### Functions

#### `chat_completion(self, messages, max_tokens)` (line 12)

No docstring

#### `get_model(self)` (line 15)

No docstring

#### `tool(self)` (line 21)

No docstring

#### `test_execute(self, tool)` (line 30)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.code.test_write_code import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/resource_manager/file_manager.py](../superagi_resource_manager_file_manager.py_docs.md)
- [superagi/tools/code/write_code.py](../superagi_tools_code_write_code.py_docs.md)
- [superagi/tools/tool_response_query_manager.py](../superagi_tools_tool_response_query_manager.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.716426Z
