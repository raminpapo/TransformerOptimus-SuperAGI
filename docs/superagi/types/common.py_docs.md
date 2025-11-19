# superagi/types/common.py - Documentation

## File Metadata
- **Path**: `superagi/types/common.py`
- **Type**: .py
- **Size**: 892 bytes
- **Lines**: 48
- **Words**: ~93
- **Last Modified**: See git history

---

## Original Source Code

```python
from abc import abstractmethod
from pydantic import BaseModel, Field


class BaseMessage(BaseModel):
    """Base message object."""

    content: str
    additional_kwargs: dict = Field(default_factory=dict)

    @property
    @abstractmethod
    def type(self) -> str:
        """Message type used."""


class HumanMessage(BaseMessage):
    """Message by human."""

    example: bool = False

    @property
    def type(self) -> str:
        return "user"


class AIMessage(BaseMessage):
    """Type of message that is spoken by the AI."""

    example: bool = False

    @property
    def type(self) -> str:
        return "assistant"


class SystemMessage(BaseMessage):
    """Used when message is system message."""

    @property
    def type(self) -> str:
        return "system"


class GitHubLinkRequest(BaseModel):
    """Used for Request body in install API"""
    github_link: str

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **5** class(es)
- **4** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from abc import abstractmethod`
- `from pydantic import BaseModel, Field`

### Classes

#### `BaseMessage` (line 5)

Base message object.

#### `HumanMessage` (line 17)

Message by human.

#### `AIMessage` (line 27)

Type of message that is spoken by the AI.

#### `SystemMessage` (line 37)

Used when message is system message.

#### `GitHubLinkRequest` (line 45)

Used for Request body in install API

### Functions

#### `type(self)` (line 13)

Message type used.

#### `type(self)` (line 23)

No docstring

#### `type(self)` (line 33)

No docstring

#### `type(self)` (line 41)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.types.common import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.584138Z
