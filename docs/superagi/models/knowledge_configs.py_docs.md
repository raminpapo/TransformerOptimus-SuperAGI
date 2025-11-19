# superagi/models/knowledge_configs.py - Documentation

## File Metadata
- **Path**: `superagi/models/knowledge_configs.py`
- **Type**: .py
- **Size**: 3,133 bytes
- **Lines**: 75
- **Words**: ~226
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, Text, String
import requests
from superagi.models.base_model import DBBaseModel
marketplace_url = "https://app.superagi.com/api"
# marketplace_url = "http://localhost:8001"


class KnowledgeConfigs(DBBaseModel):
    """
    Knowledge related configurations such as model, data_type, tokenizer, chunk_size, chunk_overlap, text_splitter, etc. are stored here.
    Attributes:
        id (int): The unique identifier of the knowledge configuration.
        knowledge_id (int): The identifier of the associated knowledge.
        key (str): The key of the configuration setting.
        value (str): The value of the configuration setting.
    """

    __tablename__ = 'knowledge_configs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    knowledge_id = Column(Integer)
    key = Column(String)
    value = Column(Text)

    def __repr__(self):
        """
        Returns a string representation of the Knowledge Configuration object.
        Returns:
            str: String representation of the Knowledge Configuration.
        """
        return f"KnowledgeConfiguration(id={self.id}, knowledge_id={self.knowledge_id}, key={self.key}, value={self.value})"
    
    @classmethod
    def fetch_knowledge_config_details_marketplace(cls, knowledge_id: int):
        headers = {'Content-Type': 'application/json'}
        response = requests.get(
            marketplace_url + f"/knowledge_configs/marketplace/details/{str(knowledge_id)}",
            headers=headers, timeout=10)
        if response.status_code == 200:
            knowledge_config_data = response.json()
            configs = {}
            for knowledge_config in knowledge_config_data:
                configs[knowledge_config["key"]] = knowledge_config["value"]
            return configs
        else:
            return []
        
    @classmethod
    def add_update_knowledge_config(cls, session, knowledge_id, knowledge_configs):
        for key, value in knowledge_configs.items():
            config = KnowledgeConfigs(knowledge_id=knowledge_id, key=key, value=value)
            session.add(config)
            session.commit()
    
    @classmethod
    def get_knowledge_config_from_knowledge_id(cls, session, knowledge_id):
        knowledge_configs = session.query(KnowledgeConfigs).filter(KnowledgeConfigs.knowledge_id == knowledge_id).all()
        configs = {}
        for knowledge_config in knowledge_configs:
            configs[knowledge_config.key] = knowledge_config.value
        return configs
    
    @classmethod
    def delete_knowledge_config(cls, session, knowledge_id):
        session.query(KnowledgeConfigs).filter(KnowledgeConfigs.knowledge_id == knowledge_id).delete()
        session.commit()
    
    @classmethod
    def get_knowledge_config_from_knowledge_id(cls, session, knowledge_id):
        knowledge_configs = session.query(KnowledgeConfigs).filter(KnowledgeConfigs.knowledge_id == knowledge_id).all()
        configs = {}
        for knowledge_config in knowledge_configs:
            configs[knowledge_config.key] = knowledge_config.value
        return configs

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, Text, String`
- `import requests
from superagi.models.base_model import DBBaseModel
marketplace_url`

### Classes

#### `KnowledgeConfigs` (line 8)

Knowledge related configurations such as model, data_type, tokenizer, chunk_size, chunk_overlap, text_splitter, etc. are stored here.
    Attributes:
        id (int): The unique identifier of the kno

### Functions

#### `__repr__(self)` (line 25)

Returns a string representation of the Knowledge Configuration object.
        Returns:
            str: String representation of the Knowledge Configuration.

#### `fetch_knowledge_config_details_marketplace(cls, knowledge_id: int)` (line 34)

No docstring

#### `add_update_knowledge_config(cls, session, knowledge_id, knowledge_configs)` (line 49)

No docstring

#### `get_knowledge_config_from_knowledge_id(cls, session, knowledge_id)` (line 56)

No docstring

#### `delete_knowledge_config(cls, session, knowledge_id)` (line 64)

No docstring

#### `get_knowledge_config_from_knowledge_id(cls, session, knowledge_id)` (line 69)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.knowledge_configs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/models/base_model.py](../superagi_models_base_model.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.021022Z
