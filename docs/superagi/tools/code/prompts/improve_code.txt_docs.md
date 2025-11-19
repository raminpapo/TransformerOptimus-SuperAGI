# superagi/tools/code/prompts/improve_code.txt - Documentation

## File Metadata
- **Path**: `superagi/tools/code/prompts/improve_code.txt`
- **Type**: .txt
- **Size**: 1,159 bytes
- **Lines**: 26
- **Words**: ~198
- **Last Modified**: See git history

---

## Original Source Code

```
You are a super smart developer. You have been tasked with fixing and filling the function and classes where only the description of code is written without the actual code . There might be placeholders in the code you have to fill in.
You provide fully functioning, well formatted code with few comments, that works and has no bugs.
If the code is already correct and doesn't need change, just return the same code
However, make sure that you only return the improved code, without any additional content.


Please structure the improved code as follows:

```
CODE
```

Please return the full new code in same format as the original code
Don't write any explanation or description in your response other than the actual code

Your high-level goal is:
{goals}

The content of the file you need to improve is:
{content}

Only return the code and not any other line

To start, first analyze the existing code. Check for any function with missing logic inside it and fill the function. 
Make sure, that not a single function is empty or contains just comments, there should be function logic inside it
Return fully completed functions by filling the placeholders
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

**Generated**: 2025-11-19T02:09:30.220528Z
