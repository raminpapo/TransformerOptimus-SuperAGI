# superagi/agent/prompts/agent_tool_input.txt - Documentation

## File Metadata
- **Path**: `superagi/agent/prompts/agent_tool_input.txt`
- **Type**: .txt
- **Size**: 824 bytes
- **Lines**: 29
- **Words**: ~92
- **Last Modified**: See git history

---

## Original Source Code

```
{tool_name} is the most suitable tool for the given instruction, use {tool_name} to perform the below instruction which lets you achieve the high level goal.

High-Level GOAL:
`{goals}`

INSTRUCTION: `{instruction}`

Respond with tool name and tool arguments to achieve the instruction.

{tool_schema}

Respond with only valid JSON conforming to the following json schema. You should generate JSON as output and not JSON schema.

JSON Schema:
{
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
            "name": {
                "type": "string",
                "description": "{tool_name}",
            },
            "args": {
                "type": "object",
                "description": "tool arguments",
            }
     },
     "required": ["name", "args"]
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

**Generated**: 2025-11-19T02:09:30.372460Z
