# superagi/resource_manager/llama_document_summary.py - Documentation

## File Metadata
- **Path**: `superagi/resource_manager/llama_document_summary.py`
- **Type**: .py
- **Size**: 2,641 bytes
- **Lines**: 65
- **Words**: ~191
- **Last Modified**: See git history

---

## Original Source Code

```python
import os

from llama_index.indices.response import ResponseMode
from llama_index.schema import Document

from superagi.config.config import get_config


class LlamaDocumentSummary:
    def __init__(self, model_name=get_config("RESOURCES_SUMMARY_MODEL_NAME", "gpt-3.5-turbo"), model_source="OpenAi", model_api_key: str = None):
        self.model_name = model_name
        self.model_api_key = model_api_key
        self.model_source = model_source

    def generate_summary_of_document(self, documents: list[Document]):
        """
        Generates summary of the documents

        :param documents: list of Document objects
        :return: summary of the documents
        """
        if documents is None or not documents:
            return
        from llama_index import LLMPredictor, ServiceContext, ResponseSynthesizer, DocumentSummaryIndex
        os.environ["OPENAI_API_KEY"] = get_config("OPENAI_API_KEY", "") or self.model_api_key
        llm_predictor_chatgpt = LLMPredictor(llm=self._build_llm())
        service_context = ServiceContext.from_defaults(llm_predictor=llm_predictor_chatgpt, chunk_size=1024)
        response_synthesizer = ResponseSynthesizer.from_args(response_mode=ResponseMode.TREE_SUMMARIZE, use_async=True)
        doc_summary_index = DocumentSummaryIndex.from_documents(
            documents=documents,
            service_context=service_context,
            response_synthesizer=response_synthesizer
        )

        return doc_summary_index.get_document_summary(documents[0].doc_id)

    def generate_summary_of_texts(self, texts: list[str]):
        """
        Generates summary of the texts

        :param texts: list of texts
        :return: summary of the texts
        """
        from llama_index import Document
        if texts is not None and len(texts) > 0:
            documents = [Document(doc_id=f"doc_id_{i}", text=text) for i, text in enumerate(texts)]
            return self.generate_summary_of_document(documents)
        raise ValueError("texts must be provided")

    def _build_llm(self):
        """
        Builds the LLM model

        :return: LLM model object
        """
        open_ai_models = ['gpt-4', 'gpt-3.5-turbo', 'gpt-3.5-turbo-16k', 'gpt-4-32k']
        if self.model_name in open_ai_models:
            from langchain.chat_models import ChatOpenAI

            openai_api_key = get_config("OPENAI_API_KEY") or self.model_api_key
            return ChatOpenAI(temperature=0, model_name=self.model_name,
                              openai_api_key=openai_api_key)

        raise Exception(f"Model name {self.model_name} not supported for document summary")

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

from llama_index.indices.response import ResponseMode
from llama_index.schema import Document

from superagi.config.config import get_config


class LlamaDocumentSummary`
- `from llama_index import LLMPredictor, ServiceContext, ResponseSynthesizer, DocumentSummaryIndex`
- `from llama_index import Document`
- `from langchain.chat_models import ChatOpenAI`

### Classes

#### `LlamaDocumentSummary` (line 9)

No docstring

### Functions

#### `__init__(self, model_name=get_config("RESOURCES_SUMMARY_MODEL_NAME", "gpt-3.5-turbo")` (line 10)

No docstring

#### `generate_summary_of_document(self, documents: list[Document])` (line 15)

Generates summary of the documents

        :param documents: list of Document objects
        :return: summary of the documents

#### `generate_summary_of_texts(self, texts: list[str])` (line 37)

Generates summary of the texts

        :param texts: list of texts
        :return: summary of the texts

#### `_build_llm(self)` (line 50)

Builds the LLM model

        :return: LLM model object

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.resource_manager.llama_document_summary import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:29.992926Z
