# tests/unit_tests/apm/test_analytics_helper.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/apm/test_analytics_helper.py`
- **Type**: .py
- **Size**: 1,230 bytes
- **Lines**: 36
- **Words**: ~79
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from superagi.models.events import Event
from superagi.apm.analytics_helper import AnalyticsHelper
from unittest.mock import MagicMock

@pytest.fixture
def organisation_id():
    return 1

@pytest.fixture
def mock_session():
    return MagicMock()

@pytest.fixture
def analytics_helper(mock_session, organisation_id):
    return AnalyticsHelper(mock_session, organisation_id)

def test_calculate_run_completed_metrics(analytics_helper, mock_session):
    mock_session.query().all.return_value = [MagicMock()]
    result = analytics_helper.calculate_run_completed_metrics()
    assert isinstance(result, dict)

def test_fetch_agent_data(analytics_helper, mock_session):
    mock_session.query().all.return_value = [MagicMock()]
    result = analytics_helper.fetch_agent_data()
    assert isinstance(result, dict)

def test_fetch_agent_runs(analytics_helper, mock_session):
    mock_session.query().all.return_value = [MagicMock()]
    result = analytics_helper.fetch_agent_runs(1)
    assert isinstance(result, list)

def test_get_active_runs(analytics_helper, mock_session):
    mock_session.query().all.return_value = [MagicMock()]
    result = analytics_helper.get_active_runs()
    assert isinstance(result, list)
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **7** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from superagi.models.events import Event
from superagi.apm.analytics_helper import AnalyticsHelper
from unittest.mock import MagicMock`

### Functions

#### `organisation_id()` (line 7)

No docstring

#### `mock_session()` (line 11)

No docstring

#### `analytics_helper(mock_session, organisation_id)` (line 15)

No docstring

#### `test_calculate_run_completed_metrics(analytics_helper, mock_session)` (line 18)

No docstring

#### `test_fetch_agent_data(analytics_helper, mock_session)` (line 23)

No docstring

#### `test_fetch_agent_runs(analytics_helper, mock_session)` (line 28)

No docstring

#### `test_get_active_runs(analytics_helper, mock_session)` (line 33)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.apm.test_analytics_helper import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/models/events.py](../superagi_models_events.py_docs.md)
- [superagi/apm/analytics_helper.py](../superagi_apm_analytics_helper.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.778067Z
