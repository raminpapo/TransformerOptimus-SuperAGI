# superagi/controllers/vector_db_indices.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/vector_db_indices.py`
- **Type**: .py
- **Size**: 2,559 bytes
- **Lines**: 52
- **Words**: ~191
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi_sqlalchemy import db
from fastapi import HTTPException, Depends, Query
from fastapi import APIRouter
from superagi.helper.auth import get_user_organisation
from superagi.models.vector_dbs import Vectordbs
from superagi.models.vector_db_indices import VectordbIndices
from superagi.models.knowledges import Knowledges
from superagi.models.knowledge_configs import KnowledgeConfigs

router = APIRouter()

@router.get("/marketplace/valid_indices/{knowledge_name}")
def get_marketplace_valid_indices(knowledge_name: str, organisation = Depends(get_user_organisation)):
    vector_dbs = Vectordbs.get_vector_db_from_organisation(db.session, organisation)
    knowledge = Knowledges.fetch_knowledge_details_marketplace(knowledge_name)
    knowledge_with_config = KnowledgeConfigs.fetch_knowledge_config_details_marketplace(knowledge['id'])
    pinecone = []
    qdrant = []
    weaviate = []
    for vector_db in vector_dbs:
        indices =  VectordbIndices.get_vector_indices_from_vectordb(db.session, vector_db.id)
        for index in indices:
            data = {"id": index.id, "name": index.name}
            data["is_valid_dimension"] = True if index.dimensions == int(knowledge_with_config["dimensions"]) else False
            data["is_valid_state"] = True if index.state != "Custom" else False
            if vector_db.db_type == "Pinecone":
                pinecone.append(data)
            if vector_db.db_type == "Qdrant":
                qdrant.append(data)
            if vector_db.db_type == "Weaviate":
                data["is_valid_dimension"] = True
                weaviate.append(data)
    return {"pinecone": pinecone, "qdrant": qdrant, "weaviate": weaviate}

@router.get("/user/valid_indices")
def get_user_valid_indices(organisation = Depends(get_user_organisation)):
    vector_dbs = Vectordbs.get_vector_db_from_organisation(db.session, organisation)
    pinecone = []
    qdrant = []
    weaviate = []
    for vector_db in vector_dbs:
        indices =  VectordbIndices.get_vector_indices_from_vectordb(db.session, vector_db.id)
        for index in indices:
            data = {"id": index.id, "name": index.name}
            data["is_valid_state"] = True if index.state == "Custom" else False
            if vector_db.db_type == "Pinecone":
                pinecone.append(data)
            if vector_db.db_type == "Qdrant":
                qdrant.append(data)
            if vector_db.db_type == "Weaviate":
                weaviate.append(data)
    return {"pinecone": pinecone, "qdrant": qdrant, "weaviate": weaviate}
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **8** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi_sqlalchemy import db`
- `from fastapi import HTTPException, Depends, Query`
- `from fastapi import APIRouter`
- `from superagi.helper.auth import get_user_organisation`
- `from superagi.models.vector_dbs import Vectordbs`
- `from superagi.models.vector_db_indices import VectordbIndices`
- `from superagi.models.knowledges import Knowledges`
- `from superagi.models.knowledge_configs import KnowledgeConfigs`

### Functions

#### `get_marketplace_valid_indices(knowledge_name: str, organisation = Depends(get_user_organisation)` (line 13)

No docstring

#### `get_user_valid_indices(organisation = Depends(get_user_organisation)` (line 36)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.vector_db_indices import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/models/knowledges.py](../superagi_models_knowledges.py_docs.md)
- [superagi/models/vector_dbs.py](../superagi_models_vector_dbs.py_docs.md)
- [superagi/models/knowledge_configs.py](../superagi_models_knowledge_configs.py_docs.md)
- [superagi/models/vector_db_indices.py](../superagi_models_vector_db_indices.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.500974Z
