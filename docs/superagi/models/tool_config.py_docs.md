# superagi/models/tool_config.py - Documentation

## File Metadata
- **Path**: `superagi/models/tool_config.py`
- **Type**: .py
- **Size**: 3,923 bytes
- **Lines**: 107
- **Words**: ~307
- **Last Modified**: See git history

---

## Original Source Code

```python
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import Session, sessionmaker
from superagi.types.key_type import ToolConfigKeyType
from superagi.models.base_model import DBBaseModel
from superagi.helper.encyption_helper import encrypt_data
import json
import yaml


class ToolConfig(DBBaseModel):
    """
        Model representing a tool configuration.

        Attributes:
            id (Integer): The primary key of the tool configuration.
            key (String): The key of the tool configuration.
            value (String): The value of the tool configuration.
            toolkit_id (Integer): The identifier of the associated toolkit.
            key_type (String): the type of key used.
            is_secret (Boolean): Whether the tool configuration is a secret.
            is_required (Boolean): Whether the tool configuration is a required field.
    """
    __tablename__ = 'tool_configs'


    id = Column(Integer, primary_key=True)
    key = Column(String)
    value = Column(String)
    toolkit_id = Column(Integer)
    key_type = Column(String)
    is_secret = Column(Boolean)
    is_required = Column(Boolean)

    def __repr__(self):
        return f"ToolConfig(id={self.id}, key='{self.key}', value='{self.value}, toolkit_id={self.toolkit_id}')"

    def to_dict(self):
        return {
            'id': self.id,
            'key': self.key,
            'value': self.value,
            'toolkit_id': {self.toolkit_id},
            'key_type': self.key_type,
            'is_secret': self.is_secret,
            'is_required': self.is_required
        }

    def to_json(self):
        return json.dumps(self.to_dict())

    @classmethod
    def from_json(cls, json_data):
        data = json.loads(json_data)
        return cls(
            id=data['id'],
            key=data['key'],
            value=data['value'],
            toolkit_id=data['toolkit_id'],
            key_type=data['key_type'],
            is_secret=data['is_secret'],
            is_required=data['is_required']
        )

    @staticmethod
    def add_or_update(session: Session, toolkit_id: int, key: str, value: str = None, key_type: str = None, is_secret: bool = False, is_required: bool = False):
        tool_config = session.query(ToolConfig).filter_by(toolkit_id=toolkit_id, key=key).first()
        if tool_config:
            # Update existing tool config
            if value is not None:
                tool_config.value = (value)

            if is_required is None:
                tool_config.is_required = False
            elif isinstance(is_required, bool):
                tool_config.is_required = is_required
            else:
                raise ValueError("is_required should be a boolean value")

            if is_secret is None:
                tool_config.is_secret = False
            elif isinstance(is_secret, bool):
                tool_config.is_secret = is_secret
            else:
                raise ValueError("is_secret should be a boolean value")

            if key_type is None:
                tool_config.key_type = ToolConfigKeyType.STRING.value
            elif isinstance(key_type,ToolConfigKeyType):
                tool_config.key_type = key_type.value
            else:
                tool_config.key_type = key_type

        else:
            # Create new tool config
            if key_type is None:
                key_type = ToolConfigKeyType.STRING.value
            if isinstance(key_type,ToolConfigKeyType):
                key_type = key_type.value    
            tool_config = ToolConfig(toolkit_id=toolkit_id, key=key, value=value, key_type=key_type, is_secret=is_secret, is_required=is_required)
            session.add(tool_config)

        session.commit()

    @classmethod
    def get_toolkit_tool_config(cls, session: Session, toolkit_id: int):
        return session.query(ToolConfig).filter_by(toolkit_id=toolkit_id).all()

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **6** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from sqlalchemy import Column, Integer, String, Boolean`
- `from sqlalchemy.orm import Session, sessionmaker`
- `from superagi.types.key_type import ToolConfigKeyType`
- `from superagi.models.base_model import DBBaseModel`
- `from superagi.helper.encyption_helper import encrypt_data`
- `import json
import yaml


class ToolConfig`

### Classes

#### `ToolConfig` (line 10)

Model representing a tool configuration.

        Attributes:
            id (Integer): The primary key of the tool configuration.
            key (String): The key of the tool configuration.
        

### Functions

#### `__repr__(self)` (line 34)

No docstring

#### `to_dict(self)` (line 37)

No docstring

#### `to_json(self)` (line 48)

No docstring

#### `from_json(cls, json_data)` (line 52)

No docstring

#### `add_or_update(session: Session, toolkit_id: int, key: str, value: str = None, key_type: str = None, is_secret: bool = False, is_required: bool = False)` (line 65)

No docstring

#### `get_toolkit_tool_config(cls, session: Session, toolkit_id: int)` (line 105)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.tool_config import ClassName, function_name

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
- [superagi/helper/encyption_helper.py](../superagi_helper_encyption_helper.py_docs.md)
- [superagi/types/key_type.py](../superagi_types_key_type.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.079979Z
