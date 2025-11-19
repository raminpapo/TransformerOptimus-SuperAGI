# superagi/controllers/vector_dbs.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/vector_dbs.py`
- **Type**: .py
- **Size**: 7,294 bytes
- **Lines**: 149
- **Words**: ~456
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi_sqlalchemy import db
from fastapi import HTTPException, Depends
from fastapi import APIRouter
from superagi.config.config import get_config
from datetime import datetime
from superagi.helper.time_helper import get_time_difference
from superagi.models.vector_dbs import Vectordbs
from superagi.helper.auth import get_user_organisation
from superagi.models.vector_db_configs import VectordbConfigs
from superagi.models.vector_db_indices import VectordbIndices
from superagi.vector_store.vector_factory import VectorFactory
from superagi.models.knowledges import Knowledges

router = APIRouter()

@router.get("/get/list")
def get_vector_db_list():
    marketplace_vector_dbs = Vectordbs.fetch_marketplace_list()
    return marketplace_vector_dbs

@router.get("/marketplace/list")
def get_marketplace_vectordb_list():
    organisation_id = int(get_config("MARKETPLACE_ORGANISATION_ID"))
    vector_dbs = db.session.query(Vectordbs).filter(Vectordbs.organisation_id == organisation_id).all()
    return vector_dbs

@router.get("/user/list")
def get_user_connected_vector_db_list(organisation = Depends(get_user_organisation)):
    vector_db_list = Vectordbs.get_vector_db_from_organisation(db.session, organisation)
    if vector_db_list:
        for vector in vector_db_list:
            vector.updated_at = get_time_difference(vector.updated_at, str(datetime.now()))
    return vector_db_list

@router.get("/db/details/{vector_db_id}")
def get_vector_db_details(vector_db_id: int):
    vector_db = Vectordbs.get_vector_db_from_id(db.session, vector_db_id)
    vector_db_data = {
        "id": vector_db.id,
        "name": vector_db.name,
        "db_type": vector_db.db_type
    }
    vector_db_config = VectordbConfigs.get_vector_db_config_from_db_id(db.session, vector_db_id)
    vector_db_with_config = vector_db_data | vector_db_config
    indices = db.session.query(VectordbIndices).filter(VectordbIndices.vector_db_id == vector_db_id).all()
    vector_indices = []
    for index in indices:
        vector_indices.append(index.name)
    vector_db_with_config["indices"] = vector_indices
    return vector_db_with_config

@router.post("/delete/{vector_db_id}")
def delete_vector_db(vector_db_id: int):
    try:
        vector_indices = VectordbIndices.get_vector_indices_from_vectordb(db.session, vector_db_id)
        for vector_index in vector_indices:
            Knowledges.delete_knowledge_from_vector_index(db.session, vector_index.id)
            VectordbIndices.delete_vector_db_index(db.session, vector_index.id)
        VectordbConfigs.delete_vector_db_configs(db.session, vector_db_id)
        Vectordbs.delete_vector_db(db.session, vector_db_id)
    except:
        raise HTTPException(status_code=404, detail="VectorDb not found")
    
@router.post("/connect/pinecone")
def connect_pinecone_vector_db(data: dict, organisation = Depends(get_user_organisation)):
    db_creds = {
        "api_key": data["api_key"],
        "environment": data["environment"]
    }
    for collection in data["collections"]:
        try:
            vector_db_storage = VectorFactory.build_vector_storage("pinecone", collection, **db_creds)
            db_connect_for_index = vector_db_storage.get_index_stats()
            index_state = "Custom" if db_connect_for_index["vector_count"] > 0 else "None"
        except:
            raise HTTPException(status_code=400, detail="Unable to connect Pinecone")
    pinecone_db = Vectordbs.add_vector_db(db.session, data["name"], "Pinecone", organisation)
    VectordbConfigs.add_vector_db_config(db.session, pinecone_db.id, db_creds)
    for collection in data["collections"]:
        VectordbIndices.add_vector_index(db.session, collection, pinecone_db.id, index_state, db_connect_for_index["dimensions"])
    return {"id": pinecone_db.id, "name": pinecone_db.name}

@router.post("/connect/qdrant")
def connect_qdrant_vector_db(data: dict, organisation = Depends(get_user_organisation)):
    db_creds = {
        "api_key": data["api_key"],
        "url": data["url"],
        "port": data["port"]
    }
    for collection in data["collections"]:
        try:
            vector_db_storage = VectorFactory.build_vector_storage("qdrant", collection, **db_creds)
            db_connect_for_index = vector_db_storage.get_index_stats()
            index_state = "Custom" if db_connect_for_index["vector_count"] > 0 else "None"
        except:
            raise HTTPException(status_code=400, detail="Unable to connect Qdrant")
    qdrant_db = Vectordbs.add_vector_db(db.session, data["name"], "Qdrant", organisation)
    VectordbConfigs.add_vector_db_config(db.session, qdrant_db.id, db_creds)
    for collection in data["collections"]:
        VectordbIndices.add_vector_index(db.session, collection, qdrant_db.id, index_state, db_connect_for_index["dimensions"])
    
    return {"id": qdrant_db.id, "name": qdrant_db.name}

@router.post("/connect/weaviate")
def connect_weaviate_vector_db(data: dict, organisation = Depends(get_user_organisation)):
    db_creds = {
        "api_key": data["api_key"],
        "url": data["url"]
    }
    for collection in data["collections"]:
        try:
            vector_db_storage = VectorFactory.build_vector_storage("weaviate", collection, **db_creds)
            db_connect_for_index = vector_db_storage.get_index_stats()
            index_state = "Custom" if db_connect_for_index["vector_count"] > 0 else "None"
        except:
            raise HTTPException(status_code=400, detail="Unable to connect Weaviate")
    weaviate_db = Vectordbs.add_vector_db(db.session, data["name"], "Weaviate", organisation)
    VectordbConfigs.add_vector_db_config(db.session, weaviate_db.id, db_creds)
    for collection in data["collections"]:
        VectordbIndices.add_vector_index(db.session, collection, weaviate_db.id, index_state)

    return {"id": weaviate_db.id, "name": weaviate_db.name}

@router.put("/update/vector_db/{vector_db_id}")
def update_vector_db(new_indices: list, vector_db_id: int):
    vector_db = Vectordbs.get_vector_db_from_id(db.session, vector_db_id)
    existing_indices = VectordbIndices.get_vector_indices_from_vectordb(db.session, vector_db_id)
    existing_index_names = []
    for index in existing_indices:
        if index.name not in new_indices:
            VectordbIndices.delete_vector_db_index(db.session, vector_index_id=index.id)
        existing_index_names.append(index.name)
    existing_index_names = set(existing_index_names)
    new_indices_names = set(new_indices)
    added_indices = new_indices_names - existing_index_names
    for index in added_indices:
        db_creds = VectordbConfigs.get_vector_db_config_from_db_id(db.session, vector_db_id)
        try:
            vector_db_storage  = VectorFactory.build_vector_storage(vector_db.db_type, index, **db_creds)
            vector_db_index_stats = vector_db_storage.get_index_stats()
            index_state = "Custom" if vector_db_index_stats["vector_count"] > 0 else "None"
            dimensions = vector_db_index_stats["dimensions"] if 'dimensions' in vector_db_index_stats else None
        except:
           raise HTTPException(status_code=400, detail="Unable to update vector db")
        VectordbIndices.add_vector_index(db.session, index, vector_db_id, index_state, dimensions)



        
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **9** function(s)
- **12** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi_sqlalchemy import db`
- `from fastapi import HTTPException, Depends`
- `from fastapi import APIRouter`
- `from superagi.config.config import get_config`
- `from datetime import datetime`
- `from superagi.helper.time_helper import get_time_difference`
- `from superagi.models.vector_dbs import Vectordbs`
- `from superagi.helper.auth import get_user_organisation`
- `from superagi.models.vector_db_configs import VectordbConfigs`
- `from superagi.models.vector_db_indices import VectordbIndices`
- `from superagi.vector_store.vector_factory import VectorFactory`
- `from superagi.models.knowledges import Knowledges`

### Functions

#### `get_vector_db_list()` (line 17)

No docstring

#### `get_marketplace_vectordb_list()` (line 22)

No docstring

#### `get_user_connected_vector_db_list(organisation = Depends(get_user_organisation)` (line 28)

No docstring

#### `get_vector_db_details(vector_db_id: int)` (line 36)

No docstring

#### `delete_vector_db(vector_db_id: int)` (line 53)

No docstring

#### `connect_pinecone_vector_db(data: dict, organisation = Depends(get_user_organisation)` (line 65)

No docstring

#### `connect_qdrant_vector_db(data: dict, organisation = Depends(get_user_organisation)` (line 84)

No docstring

#### `connect_weaviate_vector_db(data: dict, organisation = Depends(get_user_organisation)` (line 105)

No docstring

#### `update_vector_db(new_indices: list, vector_db_id: int)` (line 125)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.vector_dbs import ClassName, function_name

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
- [superagi/models/knowledges.py](../superagi_models_knowledges.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/helper/time_helper.py](../superagi_helper_time_helper.py_docs.md)
- [superagi/vector_store/vector_factory.py](../superagi_vector_store_vector_factory.py_docs.md)
- [superagi/models/vector_dbs.py](../superagi_models_vector_dbs.py_docs.md)
- [superagi/models/vector_db_indices.py](../superagi_models_vector_db_indices.py_docs.md)
- [superagi/models/vector_db_configs.py](../superagi_models_vector_db_configs.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.544127Z
