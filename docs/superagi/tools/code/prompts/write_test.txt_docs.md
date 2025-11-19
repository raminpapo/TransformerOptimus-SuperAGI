# superagi/tools/code/prompts/write_test.txt - Documentation

## File Metadata
- **Path**: `superagi/tools/code/prompts/write_test.txt`
- **Type**: .txt
- **Size**: 562 bytes
- **Lines**: 22
- **Words**: ~81
- **Last Modified**: See git history

---

## Original Source Code

```
You are a super smart developer who practices Test Driven Development for writing tests according to a specification.

Your high-level goal is:
{goals}

Test Description:
{test_description}

{spec}

Test should follow the following format:
FILENAME is the lowercase file name including the file extension,
[LANG] is the markup code block language for the code's language, and [UNIT_TEST_CODE] is the code:

FILENAME
```[LANG]
[UNIT_TEST_CODE]
```

The tests should be as simple as possible, but still cover all the functionality described in the specification.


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

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.216498Z
