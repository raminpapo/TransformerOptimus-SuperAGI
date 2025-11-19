# superagi/llms/llm_model_factory.py - Documentation

## File Metadata
- **Path**: `superagi/llms/llm_model_factory.py`
- **Type**: .py
- **Size**: 2,528 bytes
- **Lines**: 55
- **Words**: ~179
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.llms.google_palm import GooglePalm
from superagi.llms.local_llm import LocalLLM
from superagi.llms.openai import OpenAi
from superagi.llms.replicate import Replicate
from superagi.llms.hugging_face import HuggingFace
from superagi.models.models_config import ModelsConfig
from superagi.models.models import Models
from sqlalchemy.orm import sessionmaker
from superagi.models.db import connect_db


def get_model(organisation_id, api_key, model="gpt-3.5-turbo", **kwargs):
    print("Fetching model details from database...")
    engine = connect_db()
    Session = sessionmaker(bind=engine)
    session = Session()

    model_instance = session.query(Models).filter(Models.org_id == organisation_id, Models.model_name == model).first()
    response = session.query(ModelsConfig.provider).filter(ModelsConfig.org_id == organisation_id,
                                                                   ModelsConfig.id == model_instance.model_provider_id).first()
    provider_name = response.provider

    session.close()

    if provider_name == 'OpenAI':
        print("Provider is OpenAI")
        return OpenAi(model=model_instance.model_name, api_key=api_key, **kwargs)
    elif provider_name == 'Replicate':
        print("Provider is Replicate")
        return Replicate(model=model_instance.model_name, version=model_instance.version, api_key=api_key, **kwargs)
    elif provider_name == 'Google Palm':
        print("Provider is Google Palm")
        return GooglePalm(model=model_instance.model_name, api_key=api_key, **kwargs)
    elif provider_name == 'Hugging Face':
        print("Provider is Hugging Face")
        return HuggingFace(model=model_instance.model_name, end_point=model_instance.end_point, api_key=api_key, **kwargs)
    elif provider_name == 'Local LLM':
        print("Provider is Local LLM")
        return LocalLLM(model=model_instance.model_name, context_length=model_instance.context_length)
    else:
        print('Unknown provider.')

def build_model_with_api_key(provider_name, api_key):
    if provider_name.lower() == 'openai':
        return OpenAi(api_key=api_key)
    elif provider_name.lower() == 'replicate':
        return Replicate(api_key=api_key)
    elif provider_name.lower() == 'google palm':
        return GooglePalm(api_key=api_key)
    elif provider_name.lower() == 'hugging face':
        return HuggingFace(api_key=api_key)
    elif provider_name.lower() == 'local llm':
        return LocalLLM(api_key=api_key)
    else:
        print('Unknown provider.')
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **9** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.llms.google_palm import GooglePalm`
- `from superagi.llms.local_llm import LocalLLM`
- `from superagi.llms.openai import OpenAi`
- `from superagi.llms.replicate import Replicate`
- `from superagi.llms.hugging_face import HuggingFace`
- `from superagi.models.models_config import ModelsConfig`
- `from superagi.models.models import Models`
- `from sqlalchemy.orm import sessionmaker`
- `from superagi.models.db import connect_db`

### Functions

#### `get_model(organisation_id, api_key, model="gpt-3.5-turbo", **kwargs)` (line 12)

No docstring

#### `build_model_with_api_key(provider_name, api_key)` (line 43)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.llms.llm_model_factory import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/llms/google_palm.py](../superagi_llms_google_palm.py_docs.md)
- [superagi/llms/replicate.py](../superagi_llms_replicate.py_docs.md)
- [superagi/llms/hugging_face.py](../superagi_llms_hugging_face.py_docs.md)
- [superagi/llms/local_llm.py](../superagi_llms_local_llm.py_docs.md)
- [superagi/models/models_config.py](../superagi_models_models_config.py_docs.md)
- [superagi/models/db.py](../superagi_models_db.py_docs.md)
- [superagi/models/models.py](../superagi_models_models.py_docs.md)
- [superagi/llms/openai.py](../superagi_llms_openai.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.422915Z
