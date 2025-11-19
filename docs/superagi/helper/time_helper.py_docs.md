# superagi/helper/time_helper.py - Documentation

## File Metadata
- **Path**: `superagi/helper/time_helper.py`
- **Type**: .py
- **Size**: 1,666 bytes
- **Lines**: 44
- **Words**: ~207
- **Last Modified**: See git history

---

## Original Source Code

```python
from datetime import datetime


def get_time_difference(timestamp1, timestamp2):
    time_format = "%Y-%m-%d %H:%M:%S.%f"

    # Parse the given timestamp
    parsed_timestamp1 = datetime.strptime(str(timestamp1), time_format)
    parsed_timestamp2 = datetime.strptime(timestamp2, time_format)

    # Calculate the time difference
    time_difference = parsed_timestamp2 - parsed_timestamp1

    # Convert time difference to total seconds
    total_seconds = int(time_difference.total_seconds())

    # Calculate years, months, days, hours, and minutes
    years, seconds_remainder = divmod(total_seconds, (365 * 24 * 60 * 60))  # 1 year = 365 days * 24 hours * 60 minutes * 60 seconds
    months, seconds_remainder = divmod(seconds_remainder,
                                       (30 * 24 * 60 * 60))  # 1 month = 30 days * 24 hours * 60 minutes * 60 seconds
    days, seconds_remainder = divmod(seconds_remainder, 24 * 60 * 60)  # 1 day = 24 hours * 60 minutes * 60 seconds
    hours, seconds_remainder = divmod(seconds_remainder, 60 * 60)  # 1 hour = 60 minutes * 60 seconds
    minutes, _ = divmod(seconds_remainder, 60)  # 1 minute = 60 seconds

    # Create a dictionary to store the time difference
    time_difference_dict = {
        "years": years,
        "months": months,
        "days": days,
        "hours": hours,
        "minutes": minutes
    }
    return time_difference_dict


def parse_interval_to_seconds(interval: str) -> int:
    units = {"Minutes": 60, "Hours": 3600, "Days": 86400, "Weeks": 604800, "Months": 2592000}
    interval = ' '.join(interval.split())
    value, unit = interval.split(" ")

    return int(value) * units[unit]



```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **2** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from datetime import datetime`

### Functions

#### `get_time_difference(timestamp1, timestamp2)` (line 4)

No docstring

#### `parse_interval_to_seconds(interval: str)` (line 36)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.time_helper import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.330024Z
