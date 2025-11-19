# superagi/models/vector_db_configs.py - Documentation

## File Metadata
- **Path**: `superagi/models/vector_db_configs.py`
- **Type**: .py
- **Size**: 1,862 bytes
- **Lines**: 49
- **Words**: ~154
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, Text, String

from superagi.models.base_model import DBBaseModel


class VectordbConfigs(DBBaseModel):
    """
    Vector db related configurations like api_key, environment, and url are stored here
    Attributes:
        id (int): The unique identifier of the vector db configuration.
        vector_db_id (int): The identifier of the associated vector db.
        key (str): The key of the configuration setting.
        value (str): The value of the configuration setting.
    """

    __tablename__ = 'vector_db_configs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    vector_db_id = Column(Integer)
    key = Column(String)
    value = Column(Text)

    def __repr__(self):
        """
        Returns a string representation of the Agent Configuration object.
        Returns:
            str: String representation of the Agent Configuration.
        """
        return f"VectorConfiguration(id={self.id}, key={self.key}, value={self.value})"

    @classmethod
    def get_vector_db_config_from_db_id(cls, session, vector_db_id):
        vector_db_configs = session.query(VectordbConfigs).filter(VectordbConfigs.vector_db_id == vector_db_id).all()
        config_data = {}
        for config in vector_db_configs:
            config_data[config.key] = config.value
        return config_data

    @classmethod
    def add_vector_db_config(cls, session, vector_db_id, db_creds):
        for key, value in db_creds.items():
            vector_db_config = VectordbConfigs(vector_db_id=vector_db_id, key=key, value=value)
            session.add(vector_db_config)
            session.commit()

    @classmethod
    def delete_vector_db_configs(cls, session, vector_db_id):
        session.query(VectordbConfigs).filter(VectordbConfigs.vector_db_id == vector_db_id).delete()
        session.commit()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **4** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, Text, String`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `VectordbConfigs` (line 6)

Vector db related configurations like api_key, environment, and url are stored here
    Attributes:
        id (int): The unique identifier of the vector db configuration.
        vector_db_id (int): 

### Functions

#### `__repr__(self)` (line 23)

Returns a string representation of the Agent Configuration object.
        Returns:
            str: String representation of the Agent Configuration.

#### `get_vector_db_config_from_db_id(cls, session, vector_db_id)` (line 32)

No docstring

#### `add_vector_db_config(cls, session, vector_db_id, db_creds)` (line 40)

No docstring

#### `delete_vector_db_configs(cls, session, vector_db_id)` (line 47)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.vector_db_configs import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper security practices.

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

**Generated**: 2025-11-19T02:09:30.058770Z
