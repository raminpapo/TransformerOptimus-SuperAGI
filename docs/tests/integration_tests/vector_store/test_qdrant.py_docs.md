# tests/integration_tests/vector_store/test_qdrant.py - Documentation

## File Metadata
- **Path**: `tests/integration_tests/vector_store/test_qdrant.py`
- **Type**: .py
- **Size**: 1,580 bytes
- **Lines**: 66
- **Words**: ~100
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
import numpy as np

from superagi.vector_store import qdrant
from superagi.vector_store.embedding.openai import OpenAiEmbedding
from qdrant_client.models import Distance, VectorParams
from qdrant_client import QdrantClient


@pytest.fixture
def client():
    client = QdrantClient(":memory:")
    yield client


@pytest.fixture
def mock_openai_embedding(monkeypatch):
    monkeypatch.setattr(
        OpenAiEmbedding,
        "get_embedding",
        lambda self, text: np.random.random(3).tolist(),
    )


@pytest.fixture
def store(client, mock_openai_embedding):
    client.create_collection(
        collection_name="Test_collection",
        vectors_config=VectorParams(size=3, distance=Distance.COSINE),
    )
    yield qdrant.Qdrant(client, OpenAiEmbedding(api_key="test_api_key"), "Test_collection")
    client.delete_collection("Test_collection")


def test_add_texts(store):
    car_companies = [
        "Rolls-Royce",
        "Bentley",
        "Ferrari",
        "Lamborghini",
        "Aston Martin",
        "Porsche",
        "Bugatti",
        "Maserati",
        "McLaren",
        "Mercedes-Benz"
    ]
    assert len(store.add_texts(car_companies)) == len(car_companies)


def test_get_matching_text(store):
    car_companies = [
        "Rolls-Royce",
        "Bentley",
        "Ferrari",
        "Lamborghini",
        "Aston Martin",
        "Porsche",
        "Bugatti",
        "Maserati",
        "McLaren",
        "Mercedes-Benz"
    ]
    store.add_texts(car_companies)
    assert len(store.get_matching_text(k=2, text="McLaren")) == 2

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **5** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
import numpy as np

from superagi.vector_store import qdrant
from superagi.vector_store.embedding.openai import OpenAiEmbedding
from qdrant_client.models import Distance, VectorParams
from qdrant_client import QdrantClient`

### Functions

#### `client()` (line 11)

No docstring

#### `mock_openai_embedding(monkeypatch)` (line 17)

No docstring

#### `store(client, mock_openai_embedding)` (line 26)

No docstring

#### `test_add_texts(store)` (line 35)

No docstring

#### `test_get_matching_text(store)` (line 51)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.integration_tests.vector_store.test_qdrant import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

---

## Related Files

- [superagi/vector_store/embedding/openai.py](../superagi_vector_store_embedding_openai.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.875795Z
