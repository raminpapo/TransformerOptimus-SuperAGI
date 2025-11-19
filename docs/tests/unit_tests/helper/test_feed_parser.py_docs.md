# tests/unit_tests/helper/test_feed_parser.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/helper/test_feed_parser.py`
- **Type**: .py
- **Size**: 751 bytes
- **Lines**: 16
- **Words**: ~55
- **Last Modified**: See git history

---

## Original Source Code

```python
import unittest
from datetime import datetime
from superagi.helper.feed_parser import parse_feed
from superagi.models.agent_execution_feed import AgentExecutionFeed
class TestParseFeed(unittest.TestCase):
    def test_parse_feed_system(self):
        current_time = datetime.now()
        sample_feed = AgentExecutionFeed(
            id=2, agent_execution_id=100, agent_id=200, role="user",
            feed='System message', updated_at=current_time
        )

        result = parse_feed(sample_feed)
        
        self.assertEqual(result['feed'], sample_feed.feed, "Incorrect output from parse_feed function for system role")
        self.assertEqual(result['role'], sample_feed.role, "Incorrect output from parse_feed function for system role")
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import unittest
from datetime import datetime
from superagi.helper.feed_parser import parse_feed
from superagi.models.agent_execution_feed import AgentExecutionFeed
class TestParseFeed`

### Classes

#### `TestParseFeed` (line 5)

No docstring

### Functions

#### `test_parse_feed_system(self)` (line 6)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.helper.test_feed_parser import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/helper/feed_parser.py](../superagi_helper_feed_parser.py_docs.md)
- [superagi/models/agent_execution_feed.py](../superagi_models_agent_execution_feed.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.744563Z
