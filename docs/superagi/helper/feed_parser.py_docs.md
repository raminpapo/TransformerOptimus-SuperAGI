# superagi/helper/feed_parser.py - Documentation

## File Metadata
- **Path**: `superagi/helper/feed_parser.py`
- **Type**: .py
- **Size**: 2,238 bytes
- **Lines**: 59
- **Words**: ~207
- **Last Modified**: See git history

---

## Original Source Code

```python
import json
from datetime import datetime

from superagi.helper.time_helper import get_time_difference
from superagi.lib.logger import logger


def parse_feed(feed):
    """
    Helper function to parse the feed.

    Args:
        feed (AgentExecutionFeed): The feed to be parsed.

    Returns:
        dict: Parsed feed information with role, feed content, and updated timestamp.
              If parsing fails, the original feed is returned.
    """

    # Get the current time
    feed.time_difference = get_time_difference(feed.updated_at, str(datetime.now()))

    # Check if the feed belongs to an assistant role
    if feed.role == "assistant":
        try:
            # Parse the feed as JSON
            parsed = json.loads(feed.feed, strict=False)

            final_output = ""
            if "reasoning" in parsed["thoughts"]:
                final_output = "Thoughts: " + parsed["thoughts"]["reasoning"] + "\n"
            if "plan" in parsed["thoughts"]:
                final_output += "Plan: " + str(parsed["thoughts"]["plan"]) + "\n"
            if "criticism" in parsed["thoughts"]:
                final_output += "Criticism: " + parsed["thoughts"]["criticism"] + "\n"
            if "tool" in parsed:
                final_output += "Tool: " + parsed["tool"]["name"] + "\n"
            if "command" in parsed:
                final_output += "Tool: " + parsed["command"]["name"] + "\n"

            return {"role": "assistant", "feed": final_output, "updated_at": feed.updated_at,
                    "time_difference": feed.time_difference}
        except Exception:
            return {"role": "assistant", "feed": feed.feed, "updated_at": feed.updated_at,
                "time_difference": feed.time_difference}

    if feed.role == "system":
        final_output = feed.feed
        if "json-schema.org" in feed.feed:
            final_output = feed.feed.split("TOOLS:")[0]
        return {"role": "system", "feed": final_output, "updated_at": feed.updated_at,
                "time_difference": feed.time_difference}
    
    if feed.role == "user":
        return {"role": "user", "feed": feed.feed, "updated_at": feed.updated_at,
                "time_difference": feed.time_difference}
    
    return feed

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **1** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import json
from datetime import datetime

from superagi.helper.time_helper import get_time_difference
from superagi.lib.logger import logger


def parse_feed`

### Functions

#### `parse_feed(feed)` (line 8)

Helper function to parse the feed.

    Args:
        feed (AgentExecutionFeed): The feed to be parsed.

    Returns:
        dict: Parsed feed information with role, feed content, and updated timesta

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.feed_parser import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)
- [superagi/helper/time_helper.py](../superagi_helper_time_helper.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.306554Z
