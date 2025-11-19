# superagi/helper/webhook_manager.py - Documentation

## File Metadata
- **Path**: `superagi/helper/webhook_manager.py`
- **Type**: .py
- **Size**: 1,926 bytes
- **Lines**: 40
- **Words**: ~111
- **Last Modified**: See git history

---

## Original Source Code

```python
from superagi.models.agent import Agent
from superagi.models.agent_execution import AgentExecution
from superagi.models.webhooks import Webhooks
from superagi.models.webhook_events import WebhookEvents
import requests
import json
from superagi.lib.logger import logger

class WebHookManager:
    def __init__(self,session):
        self.session=session

    def agent_status_change_callback(self, agent_execution_id, curr_status, old_status):
        if curr_status=="CREATED" or agent_execution_id is None:
            return
        agent_id=AgentExecution.get_agent_execution_from_id(self.session,agent_execution_id).agent_id
        agent=Agent.get_agent_from_id(self.session,agent_id)
        org=agent.get_agent_organisation(self.session)
        org_webhooks=self.session.query(Webhooks).filter(Webhooks.org_id == org.id).all()

        for webhook_obj in org_webhooks:
            if "status" in webhook_obj.filters and curr_status in webhook_obj.filters["status"]:
                webhook_obj_body={"agent_id":agent_id,"org_id":org.id,"event":f"{old_status} to {curr_status}"}
                error=None
                request=None
                status='sent'
                try:
                    request = requests.post(webhook_obj.url.strip(), data=json.dumps(webhook_obj_body), headers=webhook_obj.headers)
                except Exception as e:
                    logger.error(f"Exception occured in webhooks {e}")
                    error=str(e)
                if request is not None and request.status_code not in [200,201] and error is None:
                    error=request.text
                if error is not None:
                    status='Error'
                webhook_event=WebhookEvents(agent_id=agent_id, run_id=agent_execution_id, event=f"{old_status} to {curr_status}", status=status, errors=error)
                self.session.add(webhook_event)
                self.session.commit()


```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **2** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from superagi.models.agent import Agent`
- `from superagi.models.agent_execution import AgentExecution`
- `from superagi.models.webhooks import Webhooks`
- `from superagi.models.webhook_events import WebhookEvents`
- `import requests
import json
from superagi.lib.logger import logger

class WebHookManager`

### Classes

#### `WebHookManager` (line 9)

No docstring

### Functions

#### `__init__(self,session)` (line 10)

No docstring

#### `agent_status_change_callback(self, agent_execution_id, curr_status, old_status)` (line 13)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.webhook_manager import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/models/agent_execution.py](../superagi_models_agent_execution.py_docs.md)
- [superagi/models/agent.py](../superagi_models_agent.py_docs.md)
- [superagi/models/webhook_events.py](../superagi_models_webhook_events.py_docs.md)
- [superagi/models/webhooks.py](../superagi_models_webhooks.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.308346Z
