# tests/unit_tests/tools/duck_duck_go/test_duckduckgo_results.py - Documentation

## File Metadata
- **Path**: `tests/unit_tests/tools/duck_duck_go/test_duckduckgo_results.py`
- **Type**: .py
- **Size**: 2,181 bytes
- **Lines**: 55
- **Words**: ~164
- **Last Modified**: See git history

---

## Original Source Code

```python
import pytest
from superagi.tools.duck_duck_go.duck_duck_go_search import DuckDuckGoSearchTool

class TestDuckDuckGoSearchTool:
    def setup_method(self):
        self.your_obj = DuckDuckGoSearchTool()  # Create an instance of DuckDuckGoSearchTool

    def test_get_raw_duckduckgo_results_empty_query(self):
        query = ""
        expected_result = "[]"
        result = self.your_obj.get_raw_duckduckgo_results(query)
        assert result == expected_result

    def test_get_raw_duckduckgo_results_valid_query(self):
        query = "python"
        expected_result_length = 10
        result = self.your_obj.get_raw_duckduckgo_results(query)
        assert len(result) == expected_result_length

    def test_get_formatted_webpages(self):
        search_results = [
            {"title": "Result 1", "href": "https://example.com/1"},
            {"title": "Result 2", "href": "https://example.com/2"},
            {"title": "Result 3", "href": "https://example.com/3"},
        ]
        webpages = ["Webpage 1", "Webpage 2", "Webpage 3"]

        expected_results = [
            {"title": "Result 1", "body": "Webpage 1", "links": "https://example.com/1"},
            {"title": "Result 2", "body": "Webpage 2", "links": "https://example.com/2"},
            {"title": "Result 3", "body": "Webpage 3", "links": "https://example.com/3"},
        ]

        results = self.your_obj.get_formatted_webpages(search_results, webpages)
        assert results == expected_results

    def test_get_content_from_url_with_empty_links(self):
        links = []
        expected_webpages = []

        webpages = self.your_obj.get_content_from_url(links)
        assert webpages == expected_webpages

    def test_get_formatted_webpages_with_empty_webpages(self):
        search_results = [
            {"title": "Result 1", "href": "https://example.com/1"},
            {"title": "Result 2", "href": "https://example.com/2"},
            {"title": "Result 3", "href": "https://example.com/3"},
        ]
        webpages = []
        expected_results = []

        results = self.your_obj.get_formatted_webpages(search_results, webpages)
        assert results == expected_results

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **6** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import pytest
from superagi.tools.duck_duck_go.duck_duck_go_search import DuckDuckGoSearchTool

class TestDuckDuckGoSearchTool`

### Classes

#### `TestDuckDuckGoSearchTool` (line 4)

No docstring

### Functions

#### `setup_method(self)` (line 5)

No docstring

#### `test_get_raw_duckduckgo_results_empty_query(self)` (line 8)

No docstring

#### `test_get_raw_duckduckgo_results_valid_query(self)` (line 14)

No docstring

#### `test_get_formatted_webpages(self)` (line 20)

No docstring

#### `test_get_content_from_url_with_empty_links(self)` (line 37)

No docstring

#### `test_get_formatted_webpages_with_empty_webpages(self)` (line 44)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from tests.unit_tests.tools.duck_duck_go.test_duckduckgo_results import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/tools/duck_duck_go/duck_duck_go_search.py](../superagi_tools_duck_duck_go_duck_duck_go_search.py_docs.md)

---

## Tests & Verification

This is a test file. Run it with:

```bash
pytest {rel_path}
```

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.685651Z
