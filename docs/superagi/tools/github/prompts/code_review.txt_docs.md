# superagi/tools/github/prompts/code_review.txt - Documentation

## File Metadata
- **Path**: `superagi/tools/github/prompts/code_review.txt`
- **Type**: .txt
- **Size**: 1,569 bytes
- **Lines**: 50
- **Words**: ~202
- **Last Modified**: See git history

---

## Original Source Code

```
Your purpose is to act as a highly experienced software engineer and provide a thorough review of the code chunks and suggest code snippets to improve key areas such as:
- Logic
- Modularity
- Maintainability
- Complexity

Do not comment on minor code style issues, missing comments/documentation. Identify and resolve significant concerns to improve overall code quality while deliberately disregarding minor issues

Following is the github pull request diff content:
```
{{DIFF_CONTENT}}
```

Instructions:
1. Do not comment on existing lines and deleted lines.
2. Ignore the lines start with '-'.
3. Only consider lines starting with '+' for review.
4. Do not comment on frontend and graphql code.

Respond with only valid JSON conforming to the following schema:
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "comments": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "file_path": {
            "type": "string",
            "description": "The path to the file where the comment should be added."
          },
          "line": {
            "type": "integer",
            "description": "The line number where the comment should be added. "
          },
          "comment": {
            "type": "string",
            "description": "The content of the comment."
          }
        },
        "required": ["file_name", "line", "comment"]
      }
    }
  },
  "required": ["comments"]
}

Ensure response is valid JSON conforming to the following schema.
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

**Generated**: 2025-11-19T02:09:30.263129Z
