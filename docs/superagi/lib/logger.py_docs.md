# superagi/lib/logger.py - Documentation

## File Metadata
- **Path**: `superagi/lib/logger.py`
- **Type**: .py
- **Size**: 2,466 bytes
- **Lines**: 80
- **Words**: ~173
- **Last Modified**: See git history

---

## Original Source Code

```python
import logging
import inspect


class CustomLogRecord(logging.LogRecord):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        frame = inspect.currentframe().f_back
        while frame:
            if frame.f_globals['__name__'] != __name__ and frame.f_globals['__name__'] != 'logging':
                break
            frame = frame.f_back

        if frame:
            self.filename = frame.f_code.co_filename
            self.lineno = frame.f_lineno
        else:
            self.filename = "unknown"
            self.lineno = 0


class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class Logger(metaclass=SingletonMeta):
    def __init__(self, logger_name='Super AGI', log_level=logging.DEBUG):
        if not hasattr(self, 'logger'):
            self.logger = logging.getLogger(logger_name)
            self.logger.setLevel(log_level)
            self.logger.makeRecord = self._make_custom_log_record

            console_handler = logging.StreamHandler()
            console_handler.setLevel(log_level)

            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S %Z')

            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

    def _make_custom_log_record(self, name, level, fn, lno, msg, args, exc_info, func=None, extra=None, sinfo=None):
        return CustomLogRecord(name, level, fn, lno, msg, args, exc_info, func=func, extra=extra, sinfo=sinfo)

    def debug(self, message, *args):
        self.logger.debug(message)
        if args:
            self.logger.debug(*args)

    def info(self, message, *args):
        self.logger.info(message)
        if args:
            self.logger.info(*args)

    def warning(self, message, *args):
        self.logger.warning(message)
        if args:
            self.logger.warning(*args)

    def error(self, message, *args):
        self.logger.error(message)
        if args:
            self.logger.error(*args)

    def critical(self, message, *args):
        self.logger.critical(message)
        if args:
            self.logger.critical(*args)


logger = Logger('Super AGI')

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **3** class(es)
- **9** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `import logging
import inspect


class CustomLogRecord`

### Classes

#### `CustomLogRecord` (line 5)

No docstring

#### `SingletonMeta` (line 23)

No docstring

#### `Logger` (line 33)

No docstring

### Functions

#### `__init__(self, *args, **kwargs)` (line 6)

No docstring

#### `__call__(cls, *args, **kwargs)` (line 26)

No docstring

#### `__init__(self, logger_name='Super AGI', log_level=logging.DEBUG)` (line 34)

No docstring

#### `_make_custom_log_record(self, name, level, fn, lno, msg, args, exc_info, func=None, extra=None, sinfo=None)` (line 50)

No docstring

#### `debug(self, message, *args)` (line 53)

No docstring

#### `info(self, message, *args)` (line 58)

No docstring

#### `warning(self, message, *args)` (line 63)

No docstring

#### `error(self, message, *args)` (line 68)

No docstring

#### `critical(self, message, *args)` (line 73)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.lib.logger import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.475100Z
