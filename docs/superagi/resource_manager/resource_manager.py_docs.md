# superagi/resource_manager/resource_manager.py - Documentation

## File Metadata
- **Path**: `superagi/resource_manager/resource_manager.py`
- **Type**: .py
- **Size**: 4,878 bytes
- **Lines**: 110
- **Words**: ~404
- **Last Modified**: See git history

---

## Original Source Code

```python
import os

from llama_index import SimpleDirectoryReader
from sqlalchemy.orm import Session

from superagi.config.config import get_config
from superagi.helper.resource_helper import ResourceHelper
from superagi.lib.logger import logger
from superagi.resource_manager.llama_vector_store_factory import LlamaVectorStoreFactory
from superagi.types.model_source_types import ModelSourceType
from superagi.types.vector_store_types import VectorStoreType
from superagi.models.agent import Agent


class ResourceManager:
    """
    Resource Manager handles creation of resources and saving them to the vector store.

    :param agent_id: The agent id to use when saving resources to the vector store.
    """

    def __init__(self, agent_id: str = None):
        self.agent_id = agent_id

    def create_llama_document(self, file_path: str):
        """
        Creates a document index from a given file path.

        :param file_path: The file path to create the document index from.
        :return: A list of documents.
        """
        if file_path is None:
            raise Exception("file_path must be provided")
        if os.path.exists(file_path):
            documents = SimpleDirectoryReader(input_files=[file_path]).load_data()
            return documents

    def create_llama_document_s3(self, file_path: str):
        """
        Creates a document index from a given file path.

        :param file_path: The file path to create the document index from.
        :return: A list of documents.
        """
        if file_path is None:
            raise Exception("file_path must be provided")
        temporary_file_path = ""
        try:
            import boto3
            s3 = boto3.client(
                's3',
                aws_access_key_id=get_config("AWS_ACCESS_KEY_ID"),
                aws_secret_access_key=get_config("AWS_SECRET_ACCESS_KEY"),
            )
            bucket_name = get_config("BUCKET_NAME")
            file = s3.get_object(Bucket=bucket_name, Key=file_path)
            file_name = file_path.split("/")[-1]
            save_directory = "/"
            temporary_file_path = save_directory + file_name
            with open(temporary_file_path, "wb") as f:
                contents = file['Body'].read()
                f.write(contents)

            documents = SimpleDirectoryReader(input_files=[temporary_file_path]).load_data()
            return documents
        except Exception as e:
            logger.error("superagi/resource_manager/resource_manager.py - create_llama_document_s3 threw : ", e)
        finally:
            if os.path.exists(temporary_file_path):
                os.remove(temporary_file_path)

    def save_document_to_vector_store(self, documents: list, resource_id: str, mode_api_key: str = None,
                                      model_source: str = ""):
        """
        Saves a document to the vector store.

        :param documents: The documents to save to the vector store.
        :param resource_id: The resource id to use when saving the documents to the vector store.
        :param mode_api_key: The mode api key to use when creating embedding to the vector store.
        """
        from llama_index import VectorStoreIndex, StorageContext
        if ModelSourceType.GooglePalm.value in model_source or ModelSourceType.Replicate.value in model_source:
            logger.info("Resource embedding not supported for Google Palm..")
            return
        import openai
        openai.api_key = get_config("OPENAI_API_KEY") or mode_api_key
        os.environ["OPENAI_API_KEY"] = get_config("OPENAI_API_KEY", "") or mode_api_key
        for docs in documents:
            if docs.metadata is None:
                docs.metadata = {}
            docs.metadata["agent_id"] = str(self.agent_id)
            docs.metadata["resource_id"] = resource_id
        vector_store = None
        storage_context = None
        vector_store_name = VectorStoreType.get_vector_store_type(get_config("RESOURCE_VECTOR_STORE") or "Redis")
        vector_store_index_name = get_config("RESOURCE_VECTOR_STORE_INDEX_NAME") or "super-agent-index"
        try:
            vector_store = LlamaVectorStoreFactory(vector_store_name, vector_store_index_name).get_vector_store()
            storage_context = StorageContext.from_defaults(vector_store=vector_store)
        except ValueError as e:
            logger.error(f"Vector store not found{e}")
        try:
            index = VectorStoreIndex.from_documents(documents, storage_context=storage_context)
            index.set_index_id(f'Agent {self.agent_id}')
        except Exception as e:
            logger.error("save_document_to_vector_store - unable to create documents from vector", e)
        # persisting the data in case of redis
        if vector_store_name == VectorStoreType.REDIS:
            vector_store.persist(persist_path="")

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **4** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import os

from llama_index import SimpleDirectoryReader
from sqlalchemy.orm import Session

from superagi.config.config import get_config
from superagi.helper.resource_helper import ResourceHelper
from superagi.lib.logger import logger
from superagi.resource_manager.llama_vector_store_factory import LlamaVectorStoreFactory
from superagi.types.model_source_types import ModelSourceType
from superagi.types.vector_store_types import VectorStoreType
from superagi.models.agent import Agent


class ResourceManager`
- `import boto3
            s3`
- `from llama_index import VectorStoreIndex, StorageContext`
- `import openai
        openai.api_key`

### Classes

#### `ResourceManager` (line 15)

Resource Manager handles creation of resources and saving them to the vector store.

    :param agent_id: The agent id to use when saving resources to the vector store.

### Functions

#### `__init__(self, agent_id: str = None)` (line 22)

No docstring

#### `create_llama_document(self, file_path: str)` (line 25)

Creates a document index from a given file path.

        :param file_path: The file path to create the document index from.
        :return: A list of documents.

#### `create_llama_document_s3(self, file_path: str)` (line 38)

Creates a document index from a given file path.

        :param file_path: The file path to create the document index from.
        :return: A list of documents.

#### `save_document_to_vector_store(self, documents: list, resource_id: str, mode_api_key: str = None,
                                      model_source: str = "")` (line 72)

Saves a document to the vector store.

        :param documents: The documents to save to the vector store.
        :param resource_id: The resource id to use when saving the documents to the vector s

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.resource_manager.resource_manager import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/types/model_source_types.py](../superagi_types_model_source_types.py_docs.md)
- [superagi/types/vector_store_types.py](../superagi_types_vector_store_types.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/helper/resource_helper.py](../superagi_helper_resource_helper.py_docs.md)
- [superagi/resource_manager/llama_vector_store_factory.py](../superagi_resource_manager_llama_vector_store_factory.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:29.986386Z
