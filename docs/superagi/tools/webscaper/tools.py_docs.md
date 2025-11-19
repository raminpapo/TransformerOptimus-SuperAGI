# superagi/tools/webscaper/tools.py - Documentation

## File Metadata
- **Path**: `superagi/tools/webscaper/tools.py`
- **Type**: .py
- **Size**: 1,240 bytes
- **Lines**: 48
- **Words**: ~124
- **Last Modified**: See git history

---

## Original Source Code

```python
from typing import Type, Optional

from pydantic import BaseModel, Field

from superagi.helper.webpage_extractor import WebpageExtractor
from superagi.llms.base_llm import BaseLlm
from superagi.tools.base_tool import BaseTool


class WebScraperSchema(BaseModel):
    website_url: str = Field(
        ...,
        description="Valid website url without any quotes.",
    )


class WebScraperTool(BaseTool):
    """
    Web Scraper tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    llm: Optional[BaseLlm] = None
    name = "WebScraperTool"
    description = (
        "Used to scrape website urls and extract text content"
    )
    args_schema: Type[WebScraperSchema] = WebScraperSchema

    class Config:
        arbitrary_types_allowed = True

    def _execute(self, website_url: str) -> tuple:
        """
        Execute the Web Scraper tool.

        Args:
            website_url : The website url to scrape.

        Returns:
            The text content of the website.
        """
        content = WebpageExtractor().extract_with_bs4(website_url)
        max_length = len(' '.join(content.split(" ")[:600]))
        return content[:max_length]
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **1** function(s)
- **5** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from typing import Type, Optional`
- `from pydantic import BaseModel, Field`
- `from superagi.helper.webpage_extractor import WebpageExtractor`
- `from superagi.llms.base_llm import BaseLlm`
- `from superagi.tools.base_tool import BaseTool`

### Classes

#### `WebScraperSchema` (line 10)

No docstring

#### `WebScraperTool` (line 17)

Web Scraper tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.

#### `Config` (line 33)

No docstring

### Functions

#### `_execute(self, website_url: str)` (line 36)

Execute the Web Scraper tool.

        Args:
            website_url : The website url to scrape.

        Returns:
            The text content of the website.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.webscaper.tools import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/base_tool.py](../superagi_tools_base_tool.py_docs.md)
- [superagi/helper/webpage_extractor.py](../superagi_helper_webpage_extractor.py_docs.md)
- [superagi/llms/base_llm.py](../superagi_llms_base_llm.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.186883Z
