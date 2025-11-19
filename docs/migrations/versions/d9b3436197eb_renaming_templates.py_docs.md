# migrations/versions/d9b3436197eb_renaming_templates.py - Documentation

## File Metadata
- **Path**: `migrations/versions/d9b3436197eb_renaming_templates.py`
- **Type**: .py
- **Size**: 1,153 bytes
- **Lines**: 35
- **Words**: ~78
- **Last Modified**: See git history

---

## Original Source Code

```python
"""renaming templates

Revision ID: d9b3436197eb
Revises: 3356a2f89a33
Create Date: 2023-06-10 09:28:28.262705

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd9b3436197eb'
down_revision = '3356a2f89a33'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.rename_table('agent_templates', 'agent_workflows')
    op.rename_table('agent_template_steps', 'agent_workflow_steps')
    with op.batch_alter_table('agent_workflow_steps') as bop:
        bop.alter_column('agent_template_id', new_column_name='agent_workflow_id')
    with op.batch_alter_table('agents') as bop:
        bop.alter_column('agent_template_id', new_column_name='agent_workflow_id')


def downgrade() -> None:
    op.rename_table('agent_workflows', 'agent_templates')
    op.rename_table('agent_workflow_steps', 'agent_template_steps')
    with op.batch_alter_table('agent_templates') as bop:
        bop.alter_column('agent_workflow_id', new_column_name='agent_template_id')
    with op.batch_alter_table('agents') as bop:
        bop.alter_column('agent_workflow_id', new_column_name='agent_template_id')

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

#### `upgrade()` (line 19)

No docstring

#### `downgrade()` (line 28)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from migrations.versions.d9b3436197eb_renaming_templates import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:29.913191Z
