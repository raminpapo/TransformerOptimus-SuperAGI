# superagi/controllers/models_controller.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/models_controller.py`
- **Type**: .py
- **Size**: 8,141 bytes
- **Lines**: 204
- **Words**: ~602
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Body
from superagi.helper.auth import check_auth, get_user_organisation
from superagi.helper.models_helper import ModelsHelper
from superagi.apm.call_log_helper import CallLogHelper
from superagi.lib.logger import logger
from superagi.models.models import Models
from superagi.models.models_config import ModelsConfig
from superagi.config.config import get_config
from superagi.controllers.types.models_types import ModelsTypes
from fastapi_sqlalchemy import db
import logging
from pydantic import BaseModel
from superagi.helper.llm_loader import LLMLoader

router = APIRouter()


class ValidateAPIKeyRequest(BaseModel):
    model_provider: str
    model_api_key: str


class StoreModelRequest(BaseModel):
    model_name: str
    description: str
    end_point: str
    model_provider_id: int
    token_limit: int
    type: str
    version: str
    context_length: Optional[int]

class ModelName (BaseModel):
    model: str

@router.post("/store_api_keys", status_code=200)
async def store_api_keys(request: ValidateAPIKeyRequest, organisation=Depends(get_user_organisation)):
    try:
        return ModelsConfig.store_api_key(db.session, organisation.id, request.model_provider, request.model_api_key)
    except Exception as e:
        logging.error(f"Error while storing API key: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/get_api_keys")
async def get_api_keys(organisation=Depends(get_user_organisation)):
    try:
        return ModelsConfig.fetch_api_keys(db.session, organisation.id)
    except Exception as e:
        logging.error(f"Error while retrieving API Keys: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/get_api_key", status_code=200)
async def get_api_key(model_provider: str = None, organisation=Depends(get_user_organisation)):
    try:
        return ModelsConfig.fetch_api_key(db.session, organisation.id, model_provider)
    except Exception as e:
        logging.error(f"Error while retrieving API Key: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/verify_end_point", status_code=200)
async def verify_end_point(model_api_key: str = None, end_point: str = None, model_provider: str = None):
    try:
        return ModelsHelper.validate_end_point(model_api_key, end_point, model_provider)
    except Exception as e:
        logging.error(f"Error validating Endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.post("/store_model", status_code=200)
async def store_model(request: StoreModelRequest, organisation=Depends(get_user_organisation)):
    try:
        #context_length = 4096
        logger.info(request)
        if 'context_length' in request.dict():
            return Models.store_model_details(db.session, organisation.id, request.model_name, request.description, request.end_point, request.model_provider_id, request.token_limit, request.type, request.version, request.context_length)
        else:
            return Models.store_model_details(db.session, organisation.id, request.model_name, request.description, request.end_point, request.model_provider_id, request.token_limit, request.type, request.version, 0)
    except Exception as e:
        logging.error(f"Error storing the Model Details: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/fetch_models", status_code=200)
async def fetch_models(organisation=Depends(get_user_organisation)):
    try:
        return Models.fetch_models(db.session, organisation.id,)
    except Exception as e:
        logging.error(f"Error Fetching Models: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/fetch_model/{model_id}", status_code=200)
async def fetch_model_details(model_id: int, organisation=Depends(get_user_organisation)):
    try:
        return Models.fetch_model_details(db.session, organisation.id, model_id)
    except Exception as e:
        logging.error(f"Error Fetching Model Details: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.post("/fetch_model_data", status_code=200)
async def fetch_data(request: ModelName, organisation=Depends(get_user_organisation)):
    try:
        return CallLogHelper(session=db.session, organisation_id=organisation.id).fetch_data(request.model)
    except Exception as e:
        logging.error(f"Error Fetching Model Details: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/get/list", status_code=200)
def get_models_list(page: int = 0, organisation=Depends(get_user_organisation)):
    """
    Get Marketplace Model list.

    Args:
        page (int, optional): The page number for pagination. Defaults to None.

    Returns:
        dict: The response containing the marketplace list.

    """
    if page < 0:
        page = 0
    marketplace_models = Models.fetch_marketplace_list(page)
    marketplace_models_with_install = Models.get_model_install_details(db.session, marketplace_models, organisation.id)
    return marketplace_models_with_install


@router.get("/marketplace/list/{page}", status_code=200)
def get_marketplace_models_list(page: int = 0):
    organisation_id = get_config("MARKETPLACE_ORGANISATION_ID")
    if organisation_id is not None:
        organisation_id = int(organisation_id)
    page_size = 16

    query = db.session.query(Models).filter(Models.org_id == organisation_id)
    if page < 0:
        models = query.all()
    else:
        models = query.offset(page * page_size).limit(page_size).all()

    models_list = []
    for model in models:
        model_dict = model.__dict__
        model_dict["provider"] = db.session.query(ModelsConfig).filter(ModelsConfig.id == model.model_provider_id).first().provider
        models_list.append(model_dict)

    return models_list


@router.get("/get/models_details", status_code=200)
def get_models_details(page: int = 0):
    """
        Get Marketplace Model list.

        Args:
            page (int, optional): The page number for pagination. Defaults to None.

        Returns:
            dict: The response containing the marketplace list.

        """
    organisation_id = get_config("MARKETPLACE_ORGANISATION_ID")
    if organisation_id is not None:
        organisation_id = int(organisation_id)

    if page < 0:
        page = 0
    marketplace_models = Models.fetch_marketplace_list(page)
    marketplace_models_with_install = Models.get_model_install_details(db.session, marketplace_models, organisation_id,
                                                                       ModelsTypes.MARKETPLACE.value)
    return marketplace_models_with_install

@router.get("/test_local_llm", status_code=200)
def test_local_llm():
    try:
        llm_loader = LLMLoader(context_length=4096)
        llm_model = llm_loader.model
        llm_grammar = llm_loader.grammar
        if llm_model is None:
            logger.error("Model not found.")
            raise HTTPException(status_code=404, detail="Error while loading the model. Please check your model path and try again.")
        if llm_grammar is None:
            logger.error("Grammar not found.")
            raise HTTPException(status_code=404, detail="Grammar not found.")

        messages = [
            {"role":"system",
             "content":"You are an AI assistant. Give response in a proper JSON format"},
             {"role":"user",
             "content":"Hi!"}
        ]
        response = llm_model.create_chat_completion(messages=messages, grammar=llm_grammar)
        content = response["choices"][0]["message"]["content"]
        logger.info(content)
        return "Model loaded successfully."
        
    except Exception as e:
        logger.info("Error: ",e)
        raise HTTPException(status_code=404, detail="Error while loading the model. Please check your model path and try again.")
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **12** function(s)
- **12** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Optional`
- `from fastapi import APIRouter, Depends, HTTPException, Query, Body`
- `from superagi.helper.auth import check_auth, get_user_organisation`
- `from superagi.helper.models_helper import ModelsHelper`
- `from superagi.apm.call_log_helper import CallLogHelper`
- `from superagi.lib.logger import logger`
- `from superagi.models.models import Models`
- `from superagi.models.models_config import ModelsConfig`
- `from superagi.config.config import get_config`
- `from superagi.controllers.types.models_types import ModelsTypes`
- `from fastapi_sqlalchemy import db`
- `import logging
from pydantic import BaseModel
from superagi.helper.llm_loader import LLMLoader

router`

### Classes

#### `ValidateAPIKeyRequest` (line 19)

No docstring

#### `StoreModelRequest` (line 24)

No docstring

#### `ModelName` (line 34)

No docstring

### Functions

#### `store_api_keys(request: ValidateAPIKeyRequest, organisation=Depends(get_user_organisation)` (line 38)

No docstring

#### `get_api_keys(organisation=Depends(get_user_organisation)` (line 47)

No docstring

#### `get_api_key(model_provider: str = None, organisation=Depends(get_user_organisation)` (line 56)

No docstring

#### `verify_end_point(model_api_key: str = None, end_point: str = None, model_provider: str = None)` (line 65)

No docstring

#### `store_model(request: StoreModelRequest, organisation=Depends(get_user_organisation)` (line 74)

No docstring

#### `fetch_models(organisation=Depends(get_user_organisation)` (line 88)

No docstring

#### `fetch_model_details(model_id: int, organisation=Depends(get_user_organisation)` (line 97)

No docstring

#### `fetch_data(request: ModelName, organisation=Depends(get_user_organisation)` (line 106)

No docstring

#### `get_models_list(page: int = 0, organisation=Depends(get_user_organisation)` (line 115)

Get Marketplace Model list.

    Args:
        page (int, optional): The page number for pagination. Defaults to None.

    Returns:
        dict: The response containing the marketplace list.

#### `get_marketplace_models_list(page: int = 0)` (line 134)

No docstring

#### `get_models_details(page: int = 0)` (line 156)

Get Marketplace Model list.

        Args:
            page (int, optional): The page number for pagination. Defaults to None.

        Returns:
            dict: The response containing the marketpla

#### `test_local_llm()` (line 179)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.models_controller import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/helper/llm_loader.py](../superagi_helper_llm_loader.py_docs.md)
- [superagi/controllers/types/models_types.py](../superagi_controllers_types_models_types.py_docs.md)
- [superagi/apm/call_log_helper.py](../superagi_apm_call_log_helper.py_docs.md)
- [superagi/models/models_config.py](../superagi_models_models_config.py_docs.md)
- [superagi/helper/models_helper.py](../superagi_helper_models_helper.py_docs.md)
- [superagi/models/models.py](../superagi_models_models.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.519985Z
