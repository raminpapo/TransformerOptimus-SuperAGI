# migrations/versions/9419b3340af7_create_agent_workflow.py - Documentation

## File Metadata
- **Path**: `migrations/versions/9419b3340af7_create_agent_workflow.py`
- **Type**: .py
- **Size**: 2,685 bytes
- **Lines**: 60
- **Words**: ~135
- **Last Modified**: See git history

---

## Original Source Code

```python
"""create agent workflow

Revision ID: 9419b3340af7
Revises: fe234ea6e9bc
Create Date: 2023-07-18 16:46:03.497943

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '9419b3340af7'
down_revision = 'fe234ea6e9bc'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table('agent_workflows',
                    sa.Column('id', sa.Integer(), nullable=False),
                    sa.Column('name', sa.String(), nullable=True),
                    sa.Column('description', sa.Text(), nullable=True),
                    sa.Column('organisation_id', sa.Integer(), nullable=True),
                    sa.Column('created_at', sa.DateTime(), nullable=True),
                    sa.Column('updated_at', sa.DateTime(), nullable=True),
                    sa.PrimaryKeyConstraint('id')
                   )

    op.create_table('agent_workflow_steps',
                    sa.Column('id', sa.Integer(), nullable=False),
                    sa.Column('step_type', sa.String(), nullable=False),
                    sa.Column('agent_workflow_id', sa.Integer(), nullable=True),
                    sa.Column('action_reference_id', sa.Integer(), nullable=True),
                    sa.Column('action_type', sa.String(), nullable=True),
                    sa.Column('unique_id', sa.String(), nullable=False),
                    sa.Column('next_steps', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
                    sa.Column('created_at', sa.DateTime(), nullable=True),
                    sa.Column('updated_at', sa.DateTime(), nullable=True),
                    sa.PrimaryKeyConstraint('id')
                    )

    op.create_table('agent_workflow_step_tools',
                    sa.Column('id', sa.Integer(), nullable=False),
                    sa.Column('unique_id', sa.String(), nullable=True),
                    sa.Column('tool_name', sa.String(), nullable=True),
                    sa.Column('input_instruction', sa.Text(), nullable=True),
                    sa.Column('output_instruction', sa.Text(), nullable=True),
                    sa.Column('history_enabled', sa.Boolean(), nullable=True),
                    sa.Column('completion_prompt', sa.Text(), nullable=True),
                    sa.Column('created_at', sa.DateTime(), nullable=True),
                    sa.Column('updated_at', sa.DateTime(), nullable=True),
                    sa.PrimaryKeyConstraint('id')
                    )

def downgrade() -> None:
    op.drop_table('agent_workflows')
    op.drop_table('agent_workflow_steps')
    op.drop_table('agent_workflow_step_tools')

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

#### `downgrade()` (line 56)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from migrations.versions.9419b3340af7_create_agent_workflow import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:29.903168Z
