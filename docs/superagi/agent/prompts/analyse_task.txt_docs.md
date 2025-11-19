# superagi/agent/prompts/analyse_task.txt - Documentation

## File Metadata
- **Path**: `superagi/agent/prompts/analyse_task.txt`
- **Type**: .txt
- **Size**: 1,261 bytes
- **Lines**: 50
- **Words**: ~126
- **Last Modified**: See git history

---

## Original Source Code

```
High level goal:
{goals}

{task_instructions}

Your Current Task: `{current_task}`

Task History:
`{task_history}`

Based on this, your job is to understand the current task, pick out key parts, and think smart and fast.
Explain why you are doing each action, create a plan, and mention any worries you might have.
Ensure next action tool is picked from the below tool list.

TOOLS:
{tools}

Respond with only valid JSON conforming to the following schema:
{
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
        "thoughts": {
            "type": "object",
            "properties": {
                "reasoning": {
                    "type": "string",
                    "description": "short reasoning",
                }
            },
            "required": ["reasoning"]
        },
        "tool": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "tool name",
                },
                "args": {
                    "type": "object",
                    "description": "tool arguments",
                }
            },
            "required": ["name", "args"]
        }
    }
}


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

**Generated**: 2025-11-19T02:09:30.371433Z
