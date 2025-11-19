# tests/unit_tests/tools/image_generation/test_dalle_image_gen.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/image_generation/test_dalle_image_gen.py`
- **Type**: .py
- **Size**: 2,813 bytes
- **Lines**: 63
- **Words**: ~155
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch, MagicMock
from superagi.tools.image_generation.dalle_image_gen import DalleImageGenTool


@patch('superagi.tools.image_generation.dalle_image_gen.OpenAiDalle')
@patch('superagi.tools.image_generation.dalle_image_gen.requests')
@patch('superagi.tools.image_generation.dalle_image_gen.Configuration')
def test_execute_dalle_image_gen_tool(mock_config, mock_requests, mock_dalle):
    # Arrange
    tool = DalleImageGenTool()
    tool.toolkit_config = MagicMock(toolkit_id=1)
    tool.toolkit_config.get_tool_config = MagicMock(return_value="test_api_key")
    tool.toolkit_config.session = MagicMock()
    tool.toolkit_config.session.query.return_value.filter.return_value.first.return_value = MagicMock(organisation_id="test_org_id")
    tool.resource_manager = MagicMock()
    mock_config.fetch_configuration = MagicMock(side_effect=("OpenAi", "test_api_key"))
    mock_dalle_instance = mock_dalle.return_value
    mock_dalle_instance.generate_image.return_value = MagicMock(
        _previous=MagicMock(data=[
            {'url': 'http://test_url1.com'},
            {'url': 'http://test_url2.com'}
        ])
    )
    mock_requests.get.return_value.content = b"test_image_data"
    prompt = "test_prompt"
    size = 512
    num = 2
    image_names = ["image1.png", "image2.png"]
  
    # Act
    result = tool._execute(prompt, image_names, size, num)

    # Assert
    assert result == "Images downloaded successfully"
    mock_dalle.assert_called_once_with(api_key="test_api_key", number_of_results=num)
    mock_dalle_instance.generate_image.assert_called_once_with(prompt, size)
    tool.resource_manager.write_binary_file.assert_any_call("image1.png", b"test_image_data")
    tool.resource_manager.write_binary_file.assert_any_call("image2.png", b"test_image_data")


@patch('superagi.tools.image_generation.dalle_image_gen.OpenAiDalle')
@patch('superagi.tools.image_generation.dalle_image_gen.requests')
@patch('superagi.tools.image_generation.dalle_image_gen.Configuration')
def test_execute_dalle_image_gen_tool_invalid_api_key(mock_config, mock_requests, mock_dalle):
    tool = DalleImageGenTool()
    tool.toolkit_config = MagicMock(toolkit_id=1)
    tool.toolkit_config.get_tool_config = MagicMock(return_value=None)
    tool.toolkit_config.session = MagicMock()
    tool.toolkit_config.session.query.return_value.filter.return_value.first.return_value = MagicMock(organisation_id="test_org_id")
    tool.resource_manager = MagicMock()
    mock_config.fetch_configuration = MagicMock(return_value="notOpenAi")

    prompt = "test_prompt"
    size = 512
    num = 2
    image_names = ["image1.png", "image2.png"]

    # Act
    result = tool._execute(prompt, image_names, size, num)

    # Assert
    assert result == "Enter your OpenAi api key in the configuration"

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch, MagicMock`
- `from superagi.tools.image_generation.dalle_image_gen import DalleImageGenTool`

### Functions

#### `test_execute_dalle_image_gen_tool(mock_config, mock_requests, mock_dalle)` (line 8)

No docstring

#### `test_execute_dalle_image_gen_tool_invalid_api_key(mock_config, mock_requests, mock_dalle)` (line 44)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.image_generation.test_dalle_image_gen import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/tools/image_generation/dalle_image_gen.py](../superagi_tools_image_generation_dalle_image_gen.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.693016Z
