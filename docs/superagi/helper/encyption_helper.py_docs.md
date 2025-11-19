# superagi/helper/encyption_helper.py - Documentation

## File Metadata
- **Path**: `superagi/helper/encyption_helper.py`
- **Type**: .py
- **Size**: 1,173 bytes
- **Lines**: 48
- **Words**: ~114
- **Last Modified**: See git history

---

## Original Source Code

```python
from cryptography.fernet import Fernet, InvalidToken, InvalidSignature

# Generate a key
# key = Fernet.generate_key()
key = b'e3mp0E0Jr3jnVb96A31_lKzGZlSTPIp4-rPaVseyn58='

cipher_suite = Fernet(key)


def encrypt_data(data):
    """
    Encrypts the given data using the Fernet cipher suite.

    Args:
        data (str): The data to be encrypted.

    Returns:
        str: The encrypted data, decoded as a string.
    """
    encrypted_data = cipher_suite.encrypt(data.encode())
    return encrypted_data.decode()


def decrypt_data(encrypted_data):
    """
    Decrypts the given encrypted data using the Fernet cipher suite.

    Args:
        encrypted_data (str): The encrypted data to be decrypted.

    Returns:
        str: The decrypted data, decoded as a string.
    """
    decrypted_data = cipher_suite.decrypt(encrypted_data.encode())
    return decrypted_data.decode()


def is_encrypted(value):
    key = b'e3mp0E0Jr3jnVb96A31_lKzGZlSTPIp4-rPaVseyn58='
    try:
        f = Fernet(key)
        f.decrypt(value)
        return True
    except (InvalidToken, InvalidSignature):
        return False
    except (ValueError, TypeError):
        return False

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **0** class(es)
- **3** function(s)
- **1** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from cryptography.fernet import Fernet, InvalidToken, InvalidSignature`

### Functions

#### `encrypt_data(data)` (line 10)

Encrypts the given data using the Fernet cipher suite.

    Args:
        data (str): The data to be encrypted.

    Returns:
        str: The encrypted data, decoded as a string.

#### `decrypt_data(encrypted_data)` (line 24)

Decrypts the given encrypted data using the Fernet cipher suite.

    Args:
        encrypted_data (str): The encrypted data to be decrypted.

    Returns:
        str: The decrypted data, decoded as 

#### `is_encrypted(value)` (line 38)

No docstring

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.helper.encyption_helper import ClassName, function_name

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

**Generated**: 2025-11-19T02:09:30.319331Z
