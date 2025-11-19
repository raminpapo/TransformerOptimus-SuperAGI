# tests/unit_tests/resource_manager/test_llama_document_creation.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/resource_manager/test_llama_document_creation.py`
- **Type**: .py
- **Size**: 1,961 bytes
- **Lines**: 52
- **Words**: ~79
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from unittest.mock import patch, MagicMock
from superagi.resource_manager.resource_manager import ResourceManager


def test_create_llama_document_s3(mocker):
    agent_id = 'test_agent'
    resource_manager = ResourceManager(agent_id)

    mock_boto_client = MagicMock()
    mock_s3_obj = {
        'Body': MagicMock(read=MagicMock(return_value='mock_file_content'))
    }
    mock_boto_client.get_object.return_value = mock_s3_obj
    mocker.patch('boto3.client', return_value=mock_boto_client)

    mocker.patch('superagi.resource_manager.resource_manager.get_config',
                 side_effect=['mock_access_key', 'mock_secret_key', 'mock_bucket'])

    mocker.patch('builtins.open', mocker.mock_open())
    mocker.patch('os.remove')

    MockSimpleDirectoryReader = MagicMock()
    mocker.patch('superagi.resource_manager.resource_manager.SimpleDirectoryReader',
                 return_value=MockSimpleDirectoryReader)

    resource_manager.create_llama_document_s3('mock_file_path')

    mock_boto_client.get_object.assert_called_once_with(
        Bucket='mock_bucket',
        Key='mock_file_path')
    MockSimpleDirectoryReader.load_data.assert_called_once()


def test_create_llama_document_s3_file_path_provided(mocker):
    resource_manager = ResourceManager('test_agent')

    mock_boto_client = MagicMock()
    mocker.patch('boto3.client', return_value=mock_boto_client)

    mocker.patch('superagi.resource_manager.resource_manager.get_config',
                 side_effect=['mock_access_key', 'mock_secret_key', 'mock_bucket'])

    mocker.patch('builtins.open', mocker.mock_open())
    mocker.patch('os.remove')

    MockSimpleDirectoryReader = MagicMock()
    mocker.patch('superagi.resource_manager.resource_manager.SimpleDirectoryReader',
                 return_value=MockSimpleDirectoryReader)

    with pytest.raises(Exception, match="file_path must be provided"):
        resource_manager.create_llama_document_s3(None)
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from unittest.mock import patch, MagicMock
from superagi.resource_manager.resource_manager import ResourceManager


def test_create_llama_document_s3`

### Functions

#### `test_create_llama_document_s3(mocker)` (line 6)

No docstring

#### `test_create_llama_document_s3_file_path_provided(mocker)` (line 35)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.resource_manager.test_llama_document_creation import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/resource_manager/resource_manager.py](../superagi_resource_manager_resource_manager.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.622019Z
