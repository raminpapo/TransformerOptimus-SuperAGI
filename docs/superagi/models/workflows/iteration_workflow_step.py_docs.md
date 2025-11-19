# superagi/models/workflows/iteration_workflow_step.py - Documentation

## File Metadata
- **Path**: `superagi/models/workflows/iteration_workflow_step.py`
- **Type**: .py
- **Size**: 4,121 bytes
- **Lines**: 123
- **Words**: ~351
- **Last Modified**: See git history

---

## Original Source Code

```python
import json

from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.dialects.postgresql import JSONB

from superagi.models.base_model import DBBaseModel


class IterationWorkflowStep(DBBaseModel):
    """
    Step of an iteration workflow

    Attributes:
        id (int): The unique identifier of the agent workflow step.
        iteration_workflow_id (int): The ID of the agent workflow to which this step belongs.
        unique_id (str): The unique identifier of the step.
        prompt (str): The prompt for the step.
        variables (str): The variables associated with the step.
        output_type (str): The output type of the step.
        step_type (str): The type of the step (TRIGGER, NORMAL).
        next_step_id (int): The ID of the next step in the workflow.
        history_enabled (bool): Indicates whether history is enabled for the step.
        completion_prompt (str): The completion prompt for the step.
    """

    __tablename__ = 'iteration_workflow_steps'

    id = Column(Integer, primary_key=True)
    iteration_workflow_id = Column(Integer)
    unique_id = Column(String)
    prompt = Column(Text)
    variables = Column(Text)
    output_type = Column(String)
    step_type = Column(String)  # TRIGGER, NORMAL
    next_step_id = Column(Integer)
    history_enabled = Column(Boolean)
    completion_prompt = Column(Text)

    def __repr__(self):
        """
        Returns a string representation of the AgentWorkflowStep object.

        Returns:
            str: String representation of the AgentWorkflowStep.
        """

        return f"AgentWorkflowStep(id={self.id}, status='{self.next_step_id}', " \
               f"prompt='{self.prompt}'"
    
    def to_dict(self):
        """
        Converts the AgentWorkflowStep object to a dictionary.

        Returns:
            dict: Dictionary representation of the AgentWorkflowStep.
        """

        return {
            'id': self.id,
            'next_step_id': self.next_step_id,
            'agent_id': self.agent_id,
            'prompt': self.prompt
        }

    def to_json(self):
        """
        Converts the AgentWorkflowStep object to a JSON string.

        Returns:
            str: JSON string representation of the AgentWorkflowStep.
        """

        return json.dumps(self.to_dict())

    @classmethod
    def from_json(cls, json_data):
        """
        Creates an AgentWorkflowStep object from a JSON string.

        Args:
            json_data (str): JSON string representing the AgentWorkflowStep.

        Returns:
            AgentWorkflowStep: AgentWorkflowStep object created from the JSON string.
        """

        data = json.loads(json_data)
        return cls(
            id=data['id'],
            prompt=data['prompt'],
            agent_id=data['agent_id'],
            next_step_id=data['next_step_id']
        )

    @classmethod
    def find_by_id(cls, session, step_id: int):
        return session.query(IterationWorkflowStep).filter(IterationWorkflowStep.id == step_id).first()

    @classmethod
    def find_or_create_step(self, session, iteration_workflow_id: int, unique_id: str,
                            prompt: str, variables: str, step_type: str, output_type: str,
                            completion_prompt: str = "", history_enabled: bool = False):
        workflow_step = session.query(IterationWorkflowStep).filter(IterationWorkflowStep.unique_id == unique_id).first()
        if workflow_step is None:
            workflow_step = IterationWorkflowStep(unique_id=unique_id)
            session.add(workflow_step)
            session.commit()

        workflow_step.prompt = prompt
        workflow_step.variables = variables
        workflow_step.step_type = step_type
        workflow_step.output_type = output_type
        workflow_step.iteration_workflow_id = iteration_workflow_id
        workflow_step.next_step_id = -1
        workflow_step.history_enabled = history_enabled
        if completion_prompt:
            workflow_step.completion_prompt = completion_prompt
        session.commit()
        return workflow_step




```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json

from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.dialects.postgresql import JSONB

from superagi.models.base_model import DBBaseModel


class IterationWorkflowStep`

### Classes

#### `IterationWorkflowStep` (line 9)

Step of an iteration workflow

    Attributes:
        id (int): The unique identifier of the agent workflow step.
        iteration_workflow_id (int): The ID of the agent workflow to which this step 

### Functions

#### `__repr__(self)` (line 39)

Returns a string representation of the AgentWorkflowStep object.

        Returns:
            str: String representation of the AgentWorkflowStep.

#### `to_dict(self)` (line 50)

Converts the AgentWorkflowStep object to a dictionary.

        Returns:
            dict: Dictionary representation of the AgentWorkflowStep.

#### `to_json(self)` (line 65)

Converts the AgentWorkflowStep object to a JSON string.

        Returns:
            str: JSON string representation of the AgentWorkflowStep.

#### `from_json(cls, json_data)` (line 76)

Creates an AgentWorkflowStep object from a JSON string.

        Args:
            json_data (str): JSON string representing the AgentWorkflowStep.

        Returns:
            AgentWorkflowStep: Age

#### `find_by_id(cls, session, step_id: int)` (line 96)

No docstring

#### `find_or_create_step(self, session, iteration_workflow_id: int, unique_id: str,
                            prompt: str, variables: str, step_type: str, output_type: str,
                            completion_prompt: str = "", history_enabled: bool = False)` (line 100)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.models.workflows.iteration_workflow_step import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.031870Z
