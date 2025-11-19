# ui.py - Documentation

## File Metadata
- **Path**: `ui.py`
- **Type**: .py
- **Size**: 2,083 bytes
- **Lines**: 62
- **Words**: ~166
- **Last Modified**: See git history

---

## Original Source Code

```python
import os
import sys
import subprocess
from time import sleep
import shutil
from sys import platform
from superagi.lib.logger import logger

def check_command(command, message):
    if not shutil.which(command):
        logger.info(message)
        sys.exit(1)


def run_npm_commands(shell=False):
    os.chdir("gui")
    try:
        subprocess.run(["npm", "install"], check=True,shell=shell)
    except subprocess.CalledProcessError:
        logger.error(f"Error during '{' '.join(sys.exc_info()[1].cmd)}'. Exiting.")
        sys.exit(1)
    os.chdir("..")


def run_server(shell=False):
    api_process = subprocess.Popen(["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"], shell=shell)
    # celery_process = None
    celery_process = subprocess.Popen(["celery", "-A", "superagi.worker", "worker", "--loglevel=info"], shell=shell)
    os.chdir("gui")
    ui_process = subprocess.Popen(["npm", "run", "dev"], shell=shell)
    os.chdir("..")
    return api_process, ui_process , celery_process


def cleanup(api_process, ui_process, celery_process):
    logger.info("Shutting down processes...")
    api_process.terminate()
    ui_process.terminate()
    celery_process.terminate()
    logger.info("Processes terminated. Exiting.")
    sys.exit(1)


if __name__ == "__main__":
    check_command("node", "Node.js is not installed. Please install it and try again.")
    check_command("npm", "npm is not installed. Please install npm to proceed.")
    check_command("uvicorn", "uvicorn is not installed. Please install uvicorn to proceed.")

    isWindows = False
    if platform == "win32" or platform == "cygwin":
        isWindows = True
    run_npm_commands(shell=isWindows)

    try:
        api_process, ui_process, celery_process = run_server(isWindows)
        while True:
            try:
                sleep(30)
            except KeyboardInterrupt:
                cleanup(api_process, ui_process, celery_process)
    except Exception as e:
        cleanup(api_process, ui_process, celery_process)
```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **4** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import os
import sys
import subprocess
from time import sleep
import shutil
from sys import platform
from superagi.lib.logger import logger

def check_command`

### Functions

#### `check_command(command, message)` (line 9)

No docstring

#### `run_npm_commands(shell=False)` (line 15)

No docstring

#### `run_server(shell=False)` (line 25)

No docstring

#### `cleanup(api_process, ui_process, celery_process)` (line 35)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from ui import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Executes system commands - ensure input validation to prevent command injection.

---

## Related Files

- [superagi/lib/logger.py](../superagi_lib_logger.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:29.895271Z
