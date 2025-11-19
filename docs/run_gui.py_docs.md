# run_gui.py - Documentation

## File Metadata
- **Path**: `run_gui.py`
- **Type**: .py
- **Size**: 1,553 bytes
- **Lines**: 51
- **Words**: ~127
- **Last Modified**: See git history

---

## Original Source Code

```python
import os
import sys
import subprocess
from time import sleep
import shutil
from superagi.lib.logger import logger

def check_command(command, message):
    if not shutil.which(command):
        logger.info(message)
        sys.exit(1)

def run_npm_commands():
    os.chdir("gui")
    try:
        subprocess.run(["npm", "install"], check=True)
    except subprocess.CalledProcessError:
        logger.error(f"Error during '{' '.join(sys.exc_info()[1].cmd)}'. Exiting.")
        sys.exit(1)
    os.chdir("..")

def run_server():
    api_process = subprocess.Popen(["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"])
    os.chdir("gui")
    ui_process = subprocess.Popen(["npm", "run", "dev"])
    os.chdir("..")
    return api_process, ui_process

def cleanup(api_process, ui_process):
    logger.info("Shutting down processes...")
    api_process.terminate()
    ui_process.terminate()
    logger.info("Processes terminated. Exiting.")
    sys.exit(1)

if __name__ == "__main__":
    check_command("node", "Node.js is not installed. Please install it and try again.")
    check_command("npm", "npm is not installed. Please install npm to proceed.")
    check_command("uvicorn", "uvicorn is not installed. Please install uvicorn to proceed.")

    run_npm_commands()

    try:
        api_process, ui_process = run_server()
        while True:
            try:
                sleep(30)
            except KeyboardInterrupt:
                cleanup(api_process, ui_process)
    except Exception as e:
        cleanup(api_process, ui_process)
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
from superagi.lib.logger import logger

def check_command`

### Functions

#### `check_command(command, message)` (line 8)

No docstring

#### `run_npm_commands()` (line 13)

No docstring

#### `run_server()` (line 22)

No docstring

#### `cleanup(api_process, ui_process)` (line 29)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from run_gui import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:31.852471Z
