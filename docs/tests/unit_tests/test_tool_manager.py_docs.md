# tests/unit_tests/test_tool_manager.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/test_tool_manager.py`
- **Type**: .py
- **Size**: 3,025 bytes
- **Lines**: 101
- **Words**: ~233
- **Last Modified**: See git history

---

## Original Source Code

```python
import json
import os
import shutil
import tempfile
from unittest.mock import Mock, patch

import pytest

from superagi.tool_manager import parse_github_url, download_tool, load_tools_config, download_and_extract_tools, \
    update_tools_json


@pytest.fixture
def tools_json_path():
    # Create a temporary directory and return the path to the tools.json file
    with tempfile.TemporaryDirectory() as temp_dir:
        yield os.path.join(temp_dir, "tools.json")


def test_parse_github_url():
    url = 'https://github.com/owner/repo'
    assert parse_github_url(url) == 'owner/repo/main'


def setup_function():
    os.makedirs('target_folder', exist_ok=True)


# Teardown function to remove the directory
def teardown_function():
    shutil.rmtree('target_folder')


@patch('requests.get')
@patch('zipfile.ZipFile')
def test_download_tool(mock_zip, mock_get):
    mock_response = Mock()
    mock_response.content = b'file content'
    mock_get.return_value = mock_response
    mock_zip.return_value.__enter__.return_value.namelist.return_value = ['owner-repo/somefile.txt']

    download_tool('https://github.com/owner/repo', 'target_folder')

    mock_get.assert_called_once_with('https://api.github.com/repos/owner/repo/zipball/main')
    mock_zip.assert_called_once_with('target_folder/tool.zip', 'r')


@patch('json.load')
def test_load_tools_config(mock_json_load):
    mock_json_load.return_value = {"tools": {"tool1": "url1", "tool2": "url2"}}

    config = load_tools_config()
    assert config == {"tool1": "url1", "tool2": "url2"}


@patch('superagi.tool_manager.download_tool')
@patch('superagi.tool_manager.load_tools_config')
def test_download_and_extract_tools(mock_load_tools_config, mock_download_tool):
    mock_load_tools_config.return_value = {"tool1": "url1", "tool2": "url2"}
    download_and_extract_tools()

    mock_load_tools_config.assert_called_once()
    mock_download_tool.assert_any_call('url1', os.path.join('superagi', 'tools', 'external_tools', 'tool1'))
    mock_download_tool.assert_any_call('url2', os.path.join('superagi', 'tools', 'external_tools', 'tool2'))


def test_update_tools_json(tools_json_path):
    # Create an initial tools.json file with some data
    initial_data = {
        "tools": {
            "tool1": "link1",
            "tool2": "link2"
        }
    }
    with open(tools_json_path, "w") as file:
        json.dump(initial_data, file)

    # Define the folder links to be updated
    folder_links = {
        "tool3": "link3",
        "tool4": "link4"
    }

    # Call the function to update the tools.json file
    update_tools_json(tools_json_path, folder_links)

    # Read the updated tools.json file
    with open(tools_json_path, "r") as file:
        updated_data = json.load(file)

    # Assert that the data was updated correctly
    expected_data = {
        "tools": {
            "tool1": "link1",
            "tool2": "link2",
            "tool3": "link3",
            "tool4": "link4"
        }
    }
    assert updated_data == expected_data

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **8** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json
import os
import shutil
import tempfile
from unittest.mock import Mock, patch

import pytest

from superagi.tool_manager import parse_github_url, download_tool, load_tools_config, download_and_extract_tools,`

### Functions

#### `tools_json_path()` (line 14)

No docstring

#### `test_parse_github_url()` (line 20)

No docstring

#### `setup_function()` (line 25)

No docstring

#### `teardown_function()` (line 30)

No docstring

#### `test_download_tool(mock_zip, mock_get)` (line 36)

No docstring

#### `test_load_tools_config(mock_json_load)` (line 49)

No docstring

#### `test_download_and_extract_tools(mock_load_tools_config, mock_download_tool)` (line 58)

No docstring

#### `test_update_tools_json(tools_json_path)` (line 67)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.test_tool_manager import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tool_manager.py](../superagi_tool_manager.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.865878Z
