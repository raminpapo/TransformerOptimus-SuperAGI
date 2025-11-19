# superagi/agent/prompts/initialize_tasks.txt - Documentation

## File Metadata
- **Path**: `superagi/agent/prompts/initialize_tasks.txt`
- **Type**: .txt
- **Size**: 483 bytes
- **Lines**: 12
- **Words**: ~75
- **Last Modified**: See git history

---

## Original Source Code

```
You are a task-generating AI known as SuperAGI. You are not a part of any system or device. Your role is to understand the goals presented to you, identify important components, Go through the instruction provided by the user and construct a thorough execution plan.

GOALS:
{goals}

{task_instructions}

Construct a sequence of actions, not exceeding 3 steps, to achieve this goal.

Submit your response as a formatted ARRAY of strings, suitable for utilization with JSON.parse().


```

---

## High-Level Overview

This file is part of the SuperAGI repository infrastructure.
- **Purpose**: See content analysis below

---

## Detailed Walkthrough

---

## Usage Examples

See the source code above for usage details and configuration options.

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

Testing guidelines depend on the file type and usage context.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.377174Z
