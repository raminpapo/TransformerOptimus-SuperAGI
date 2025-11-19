# superagi/models/marketplace_stats.py - Documentation

## File Metadata
- **Path**: `superagi/models/marketplace_stats.py`
- **Type**: .py
- **Size**: 2,327 bytes
- **Lines**: 56
- **Words**: ~177
- **Last Modified**: See git history

---

## Original Source Code

```python
from __future__ import annotations

from sqlalchemy import Column, Integer, String
import requests
# from superagi.models import AgentConfiguration
from superagi.models.base_model import DBBaseModel

marketplace_url = "https://app.superagi.com/api"
# marketplace_url = "http://localhost:8001"

class MarketPlaceStats(DBBaseModel):
    """
    Represents an knowledge entity.
    Attributes:
        id (int): The unique identifier of the marketplace stats.
        reference_id (int): The unique identifier of the reference.
        reference_name (str): The name of the reference used.
        key (str): The key for the statistical value.
        value (int): The value for the specified key.
    """

    __tablename__ = 'marketplace_stats'

    id = Column(Integer, primary_key=True, autoincrement=True)
    reference_id = Column(Integer)
    reference_name = Column(String)
    key = Column(String)
    value = Column(Integer)

    def __repr__(self):
        """
        Returns a string representation of the MarketplaceStats object.
        """
        return f"Knowledge(id={self.id}, reference_id='{self.reference_id}', reference_name='{self.reference_name}', " \
               f"key='{self.key}', value='{self.value}'"

    @classmethod
    def get_knowledge_installation_number(cls, knowledge_id: int):
        headers = {'Content-Type': 'application/json'}
        response = requests.get(
            marketplace_url + f"/marketplace/knowledge/downloads/{str(knowledge_id)}",
            headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return []
    
    @classmethod
    def update_knowledge_install_number(cls, session, knowledge_id, install_number):
        knowledge_install_number = session.query(MarketPlaceStats).filter(MarketPlaceStats.reference_id == knowledge_id, MarketPlaceStats.reference_name == "KNOWLEDGE", MarketPlaceStats.key == "download_count").first()
        if knowledge_install_number is None:
            knowledge_install_number = MarketPlaceStats(reference_id=knowledge_id, reference_name="KNOWLEDGE", key="download_count", value=str(install_number))
            session.add(knowledge_install_number)
        else:
            knowledge_install_number.value = str(install_number)
        session.commit()
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **3** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from __future__ import annotations`
- `from sqlalchemy import Column, Integer, String`
- `import requests`
- `from superagi.models import AgentConfiguration`
- `from superagi.models.base_model import DBBaseModel`

### Classes

#### `MarketPlaceStats` (line 11)

Represents an knowledge entity.
    Attributes:
        id (int): The unique identifier of the marketplace stats.
        reference_id (int): The unique identifier of the reference.
        reference_

### Functions

#### `__repr__(self)` (line 30)

Returns a string representation of the MarketplaceStats object.

#### `get_knowledge_installation_number(cls, knowledge_id: int)` (line 38)

No docstring

#### `update_knowledge_install_number(cls, session, knowledge_id, install_number)` (line 49)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.marketplace_stats import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.061639Z
