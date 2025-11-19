# superagi/tools/searx/search_scraper.py - Documentation

## File Metadata
- **Path**: `superagi/tools/searx/search_scraper.py`
- **Type**: .py
- **Size**: 3,143 bytes
- **Lines**: 111
- **Words**: ~332
- **Last Modified**: See git history

---

## Original Source Code

```python
import random
from typing import List
import httpx
from bs4 import BeautifulSoup
from pydantic import BaseModel
from superagi.lib.logger import logger


searx_hosts = ["https://search.ononoki.org", "https://searx.be", "https://search.us.projectsegfau.lt"]

class SearchResult(BaseModel):
    """
    Represents a single search result from Searx

    Attributes:
        id : The ID of the search result.
        title : The title of the search result.
        link : The link of the search result.
        description : The description of the search result.
        sources : The sources of the search result.
    """
    id: int
    title: str
    link: str
    description: str
    sources: List[str]

    def __str__(self):
        return f"""{self.id}. {self.title} - {self.link} 
{self.description}"""

def search(query):
    """
    Gets the raw HTML of a searx search result page

    Args:
        query : The query to search for.
    """
    # TODO: use a better strategy for choosing hosts. Could use this list: https://searx.space/data/instances.json
    searx_url = random.choice(searx_hosts)
    res = httpx.get(
        searx_url + "/search", params={"q": query}, headers={"User-Agent": "Mozilla/5.0 (X11; Linux i686; rv:109.0) Gecko/20100101 Firefox/114.0"}
    )
    if res.status_code != 200:
        logger.info(res.status_code, searx_url)
        raise Exception(f"Searx returned {res.status_code} status code")

    return res.text

def clean_whitespace(s: str):
    """
    Cleans up whitespace in a string

    Args:
        s : The string to clean up.

    Returns:
        The cleaned up string.
    """
    return " ".join(s.split())


def scrape_results(html):
    """
    Converts raw HTML into a list of SearchResult objects

    Args:
        html : The raw HTML to convert.

    Returns:
        A list of SearchResult objects.
    """
    soup = BeautifulSoup(html, "html.parser")
    result_divs = soup.find_all(attrs={"class": "result"})
    
    result_list = []
    n = 1
    for result_div in result_divs:
        if result_div is None:
            continue
        # Needed to work on multiple versions of Searx
        header = result_div.find(["h4", "h3"])
        if header is None:
            continue
        link = header.find("a")["href"]
        title = header.text.strip()

        description = clean_whitespace(result_div.find("p").text)

        # Needed to work on multiple versions of Searx
        sources_container = result_div.find(
            attrs={"class": "pull-right"}
        ) or result_div.find(attrs={"class": "engines"}) 
        source_spans = sources_container.find_all("span")
        sources = []
        for s in source_spans:
            sources.append(s.text.strip())

        result = SearchResult(
            id=n, title=title, link=link, description=description, sources=sources
        )
        result_list.append(result)
        n += 1

    return result_list


def search_results(query):
    '''Returns a text summary of the search results via the SearchResult.__str__ method'''
    return "\n\n".join(list(map(lambda x: str(x), scrape_results(search(query)))))

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **1** class(es)
- **5** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import random
from typing import List
import httpx
from bs4 import BeautifulSoup
from pydantic import BaseModel
from superagi.lib.logger import logger


searx_hosts`

### Classes

#### `SearchResult` (line 11)

Represents a single search result from Searx

    Attributes:
        id : The ID of the search result.
        title : The title of the search result.
        link : The link of the search result.
  

### Functions

#### `__str__(self)` (line 28)

No docstring

#### `search(query)` (line 32)

Gets the raw HTML of a searx search result page

    Args:
        query : The query to search for.

#### `clean_whitespace(s: str)` (line 50)

Cleans up whitespace in a string

    Args:
        s : The string to clean up.

    Returns:
        The cleaned up string.

#### `scrape_results(html)` (line 63)

Converts raw HTML into a list of SearchResult objects

    Args:
        html : The raw HTML to convert.

    Returns:
        A list of SearchResult objects.

#### `search_results(query)` (line 108)

Returns a text summary of the search results via the SearchResult.__str__ method

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.tools.searx.search_scraper import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.277380Z
