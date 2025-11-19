# migrations/versions/2fbd6472112c_add_feed_group_id_to_execution_and_feed.py - Documentation

## File Metadata
- **Path**: `migrations/versions/2fbd6472112c_add_feed_group_id_to_execution_and_feed.py`
- **Type**: .py
- **Size**: 744 bytes
- **Lines**: 27
- **Words**: ~65
- **Last Modified**: See git history

---

## Original Source Code

```python
"""add feed group id to execution and feed

Revision ID: 2fbd6472112c
Revises: 5184645e9f12
Create Date: 2023-08-01 17:09:16.183863

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '2fbd6472112c'
down_revision = '5184645e9f12'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column('agent_executions',
                  sa.Column('current_feed_group_id', sa.String(), nullable=True, server_default="DEFAULT"))
    op.add_column('agent_execution_feeds', sa.Column('feed_group_id', sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column('agent_executions', 'current_feed_group_id')
    op.drop_column('agent_execution_feeds', 'feed_group_id')

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **2** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from alembic import op`
- `import sqlalchemy as sa`

### Functions

#### `upgrade()` (line 18)

No docstring

#### `downgrade()` (line 24)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from migrations.versions.2fbd6472112c_add_feed_group_id_to_execution_and_feed import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:29.915962Z
