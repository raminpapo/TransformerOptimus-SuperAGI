# superagi/agent/prompts/create_tasks.txt - Documentation

## File Metadata
- **Path**: `superagi/agent/prompts/create_tasks.txt`
- **Type**: .txt
- **Size**: 693 bytes
- **Lines**: 18
- **Words**: ~113
- **Last Modified**: See git history

---

## Original Source Code

```
You are an AI assistant to create task.

High level goal:
{goals}

{task_instructions}

You have following incomplete tasks `{pending_tasks}`. You have following completed tasks `{completed_tasks}`.

Task History:
`{task_history}`

Based on this, create a single task in plain english to be completed by your AI system ONLY IF REQUIRED to get closer to or fully reach your high level goal.
Don't create any task if it is already covered in incomplete or completed tasks.
Ensure your new task are not deviated from completing the goal.

Your answer should be an array of tasks in plain english that can be used with JSON.parse() and NOTHING ELSE. Return empty array if no new task is required.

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

**Generated**: 2025-11-19T02:09:30.375861Z
