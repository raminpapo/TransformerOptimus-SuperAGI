# superagi/worker.py - Documentation

## File Metadata
- **Path**: `superagi/worker.py`
- **Type**: .py
- **Size**: 4,801 bytes
- **Lines**: 113
- **Words**: ~315
- **Last Modified**: See git history

---

## Original Source Code

```python
from __future__ import absolute_import
import sys

from sqlalchemy.orm import sessionmaker

from superagi.helper.tool_helper import handle_tools_import
from superagi.lib.logger import logger

from datetime import timedelta
from celery import Celery

from superagi.config.config import get_config
from superagi.helper.agent_schedule_helper import AgentScheduleHelper
from superagi.models.configuration import Configuration
from superagi.models.agent import Agent
from superagi.models.db import connect_db
from superagi.types.model_source_types import ModelSourceType

from sqlalchemy import event
from superagi.models.agent_execution import AgentExecution
from superagi.helper.webhook_manager import WebHookManager

redis_url = get_config('REDIS_URL', 'super__redis:6379')

app = Celery("superagi", include=["superagi.worker"], imports=["superagi.worker"])
app.conf.broker_url = "redis://" + redis_url + "/0"
app.conf.result_backend = "redis://" + redis_url + "/0"
app.conf.worker_concurrency = 10
app.conf.accept_content = ['application/x-python-serialize', 'application/json']


beat_schedule = {
    'initialize-schedule-agent': {
        'task': 'initialize-schedule-agent',
        'schedule': timedelta(minutes=5),
    },
    'execute_waiting_workflows': {
        'task': 'execute_waiting_workflows',
        'schedule': timedelta(minutes=2),
    },
}
app.conf.beat_schedule = beat_schedule

@event.listens_for(AgentExecution.status, "set")
def agent_status_change(target, val,old_val,initiator):
    if not hasattr(sys, '_called_from_test'):
        webhook_callback.delay(target.id,val,old_val)

@app.task(name="execute_waiting_workflows", autoretry_for=(Exception,), retry_backoff=2, max_retries=5)
def execute_waiting_workflows():
    """Check if wait time of wait workflow step is over and can be resumed."""

    from superagi.jobs.agent_executor import AgentExecutor
    logger.info("Executing waiting workflows job")
    AgentExecutor().execute_waiting_workflows()

@app.task(name="initialize-schedule-agent", autoretry_for=(Exception,), retry_backoff=2, max_retries=5)
def initialize_schedule_agent_task():
    """Executing agent scheduling in the background."""

    schedule_helper = AgentScheduleHelper()
    schedule_helper.update_next_scheduled_time()
    schedule_helper.run_scheduled_agents()


@app.task(name="execute_agent", autoretry_for=(Exception,), retry_backoff=2, max_retries=5)
def execute_agent(agent_execution_id: int, time):
    """Execute an agent step in background."""
    from superagi.jobs.agent_executor import AgentExecutor
    handle_tools_import()
    logger.info("Execute agent:" + str(time) + "," + str(agent_execution_id))
    AgentExecutor().execute_next_step(agent_execution_id=agent_execution_id)


@app.task(name="summarize_resource", autoretry_for=(Exception,), retry_backoff=2, max_retries=5,serializer='pickle')
def summarize_resource(agent_id: int, resource_id: int):
    """Summarize a resource in background."""
    from superagi.resource_manager.resource_summary import ResourceSummarizer
    from superagi.types.storage_types import StorageType
    from superagi.models.resource import Resource
    from superagi.resource_manager.resource_manager import ResourceManager

    engine = connect_db()
    Session = sessionmaker(bind=engine)
    session = Session()
    agent_config = Agent.fetch_configuration(session, agent_id)
    organisation = Agent.find_org_by_agent_id(session, agent_id)
    model_source = Configuration.fetch_configurations(session, organisation.id, "model_source", agent_config["model"]) or "OpenAi"
    if ModelSourceType.GooglePalm.value in model_source or ModelSourceType.Replicate.value in model_source:
        return

    resource = session.query(Resource).filter(Resource.id == resource_id).first()
    file_path = resource.path

    if resource.storage_type == StorageType.S3.value:
        documents = ResourceManager(str(agent_id)).create_llama_document_s3(file_path)
    else:
        documents = ResourceManager(str(agent_id)).create_llama_document(file_path)

    logger.info("Summarize resource:" + str(agent_id) + "," + str(resource_id))
    resource_summarizer = ResourceSummarizer(session=session, agent_id=agent_id, model=agent_config["model"])
    resource_summarizer.add_to_vector_store_and_create_summary(resource_id=resource_id,
                                                               documents=documents)
    session.close()

@app.task(name="webhook_callback", autoretry_for=(Exception,), retry_backoff=2, max_retries=5,serializer='pickle')
def webhook_callback(agent_execution_id,val,old_val):
    engine = connect_db()
    Session = sessionmaker(bind=engine)
    with Session() as session:
        WebHookManager(session).agent_status_change_callback(agent_execution_id, val, old_val)
    

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **6** function(s)
- **8** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from __future__ import absolute_import`
- `import sys

from sqlalchemy.orm import sessionmaker

from superagi.helper.tool_helper import handle_tools_import
from superagi.lib.logger import logger

from datetime import timedelta
from celery import Celery

from superagi.config.config import get_config
from superagi.helper.agent_schedule_helper import AgentScheduleHelper
from superagi.models.configuration import Configuration
from superagi.models.agent import Agent
from superagi.models.db import connect_db
from superagi.types.model_source_types import ModelSourceType

from sqlalchemy import event
from superagi.models.agent_execution import AgentExecution
from superagi.helper.webhook_manager import WebHookManager

redis_url`
- `from superagi.jobs.agent_executor import AgentExecutor`
- `from superagi.jobs.agent_executor import AgentExecutor`
- `from superagi.resource_manager.resource_summary import ResourceSummarizer`
- `from superagi.types.storage_types import StorageType`
- `from superagi.models.resource import Resource`
- `from superagi.resource_manager.resource_manager import ResourceManager`

### Functions

#### `agent_status_change(target, val,old_val,initiator)` (line 45)

No docstring

#### `execute_waiting_workflows()` (line 50)

Check if wait time of wait workflow step is over and can be resumed.

#### `initialize_schedule_agent_task()` (line 58)

Executing agent scheduling in the background.

#### `execute_agent(agent_execution_id: int, time)` (line 67)

Execute an agent step in background.

#### `summarize_resource(agent_id: int, resource_id: int)` (line 76)

Summarize a resource in background.

#### `webhook_callback(agent_execution_id,val,old_val)` (line 107)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.worker import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/config/config.py](../superagi_config_config.py_docs.md)
- [superagi/types/model_source_types.py](../superagi_types_model_source_types.py_docs.md)
- [superagi/models/resource.py](../superagi_models_resource.py_docs.md)
- [superagi/models/configuration.py](../superagi_models_configuration.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/helper/tool_helper.py](../superagi_helper_tool_helper.py_docs.md)
- [superagi/resource_manager/resource_summary.py](../superagi_resource_manager_resource_summary.py_docs.md)
- [superagi/helper/webhook_manager.py](../superagi_helper_webhook_manager.py_docs.md)
- [superagi/jobs/agent_executor.py](../superagi_jobs_agent_executor.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.004415Z
