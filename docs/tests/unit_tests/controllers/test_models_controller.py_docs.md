# tests/unit_tests/controllers/test_models_controller.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/controllers/test_models_controller.py`
- **Type**: .py
- **Size**: 5,116 bytes
- **Lines**: 118
- **Words**: ~294
- **Last Modified**: See git history

---

## Original Source Code

```python
from unittest.mock import patch, MagicMock
import pytest
from fastapi.testclient import TestClient
from main import app
from llama_cpp import Llama
from llama_cpp import LlamaGrammar
import llama_cpp

from superagi.helper.llm_loader import LLMLoader 

client = TestClient(app)

@patch('superagi.controllers.models_controller.db')
def test_store_api_keys_success(mock_get_db):
    request = {
        "model_provider": "mock_provider",
        "model_api_key": "mock_key"
    }
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:

        response = client.post("/models_controller/store_api_keys", json=request)
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_get_api_keys_success(mock_get_db):
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.get("/models_controller/get_api_keys")
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
@patch('superagi.controllers.models_controller.ModelsConfig.fetch_api_key', return_value = {})
def test_get_api_key_success(mock_fetch_api_key, mock_get_db):
    params = {
        "model_provider": "model"
    }
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.get("/models_controller/get_api_key", params=params)
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_verify_end_point_success(mock_get_db):
    with patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.get("/models_controller/verify_end_point?model_api_key=mock_key&end_point=mock_point&model_provider=mock_provider")
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_store_model_success(mock_get_db):
    request = {
        "model_name": "mock_model",
        "description": "mock_description",
        "end_point": "mock_end_point",
        "model_provider_id": 1,
        "token_limit": 10,
        "type": "mock_type",
        "version": "mock_version",
        "context_length":4096
    }
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.post("/models_controller/store_model", json=request)
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_fetch_models_success(mock_get_db):
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.get("/models_controller/fetch_models")
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_fetch_model_details_success(mock_get_db):
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.get("/models_controller/fetch_model/1")
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_fetch_data_success(mock_get_db):
    request = {
        "model": "model"
    }
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.post("/models_controller/fetch_model_data", json=request)
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_get_marketplace_models_list_success(mock_get_db):
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db, \
        patch('superagi.controllers.models_controller.requests.get') as mock_get:

        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        response = client.get("/models_controller/marketplace/list/0")
        assert response.status_code == 200

@patch('superagi.controllers.models_controller.db')
def test_get_marketplace_models_list_success(mock_get_db):
    with patch('superagi.helper.auth.get_user_organisation') as mock_get_user_org, \
        patch('superagi.helper.auth.db') as mock_auth_db:
        response = client.get("/models_controller/marketplace/list/0")
        assert response.status_code == 200

def test_get_local_llm():
    with(patch.object(LLMLoader, 'model', new_callable=MagicMock)) as mock_model:
        with(patch.object(LLMLoader, 'grammar', new_callable=MagicMock)) as mock_grammar:

            mock_model.create_chat_completion.return_value = {"choices": [{"message": {"content": "Hello!"}}]}

            response = client.get("/models_controller/test_local_llm")

            assert response.status_code == 200
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **11** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from unittest.mock import patch, MagicMock`
- `import pytest
from fastapi.testclient import TestClient
from main import app
from llama_cpp import Llama
from llama_cpp import LlamaGrammar
import llama_cpp

from superagi.helper.llm_loader import LLMLoader 

client`

### Functions

#### `test_store_api_keys_success(mock_get_db)` (line 14)

No docstring

#### `test_get_api_keys_success(mock_get_db)` (line 26)

No docstring

#### `test_get_api_key_success(mock_fetch_api_key, mock_get_db)` (line 34)

No docstring

#### `test_verify_end_point_success(mock_get_db)` (line 44)

No docstring

#### `test_store_model_success(mock_get_db)` (line 50)

No docstring

#### `test_fetch_models_success(mock_get_db)` (line 67)

No docstring

#### `test_fetch_model_details_success(mock_get_db)` (line 74)

No docstring

#### `test_fetch_data_success(mock_get_db)` (line 81)

No docstring

#### `test_get_marketplace_models_list_success(mock_get_db)` (line 91)

No docstring

#### `test_get_marketplace_models_list_success(mock_get_db)` (line 104)

No docstring

#### `test_get_local_llm()` (line 110)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.controllers.test_models_controller import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/helper/llm_loader.py](../superagi_helper_llm_loader.py_docs.md)
- [main.py](../main.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.845191Z
