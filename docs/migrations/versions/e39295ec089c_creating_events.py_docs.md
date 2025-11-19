# migrations/versions/e39295ec089c_creating_events.py - Documentation

## File Metadata
- **Path**: `migrations/versions/e39295ec089c_creating_events.py`
- **Type**: .py
- **Size**: 1,528 bytes
- **Lines**: 41
- **Words**: ~109
- **Last Modified**: See git history

---

## Original Source Code

```python
"""creating events

Revision ID: e39295ec089c
Revises: 7a3e336c0fba
Create Date: 2023-06-30 12:23:12.269999

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'e39295ec089c'
down_revision = '467e85d5e1cd'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table('events',
    sa.Column('created_at', sa.DateTime(), nullable=True),
    sa.Column('updated_at', sa.DateTime(), nullable=True),
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('event_name', sa.String(), nullable=False),
    sa.Column('event_value', sa.Integer(), nullable=False),
    sa.Column('event_property', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('agent_id', sa.Integer(), nullable=True),
    sa.Column('org_id', sa.Integer(), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )

    # Use naming convention similar to the reference code for the index creation
    op.create_index(op.f('ix_events_agent_id'), 'events', ['agent_id'], unique=False)
    op.create_index(op.f('ix_events_org_id'), 'events', ['org_id'], unique=False)
    op.create_index(op.f('ix_events_event_property'), 'events', ['event_property'], unique=False)

def downgrade() -> None:
    op.drop_index(op.f('ix_events_event_property'), table_name='events')
    op.drop_index(op.f('ix_events_org_id'), table_name='events')
    op.drop_index(op.f('ix_events_agent_id'), table_name='events')
    op.drop_table('events')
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
- `import sqlalchemy as sa
from sqlalchemy.dialects import postgresql`

### Functions

#### `upgrade()` (line 19)

No docstring

#### `downgrade()` (line 37)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from migrations.versions.e39295ec089c_creating_events import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:29.930224Z
