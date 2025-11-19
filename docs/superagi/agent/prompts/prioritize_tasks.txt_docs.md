# superagi/agent/prompts/prioritize_tasks.txt - Documentation

## File Metadata
- **Path**: `superagi/agent/prompts/prioritize_tasks.txt`
- **Type**: .txt
- **Size**: 629 bytes
- **Lines**: 14
- **Words**: ~99
- **Last Modified**: See git history

---

## Original Source Code

```
You are a task prioritization AI assistant.

High level goal:
{goals}

{task_instructions}

You have following incomplete tasks `{pending_tasks}`. You have following completed tasks `{completed_tasks}`.

Based on this, evaluate the incomplete tasks and sort them in the order of execution. In output first task will be executed first and so on.
Remove if any tasks are unnecessary or duplicate incomplete tasks. Remove tasks if they are already covered in completed tasks.
Remove tasks if it does not help in achieving the main goal.

Your answer should be an array of strings that can be used with JSON.parse() and NOTHING ELSE.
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

**Generated**: 2025-11-19T02:09:30.370461Z
