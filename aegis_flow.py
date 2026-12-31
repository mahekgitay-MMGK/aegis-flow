#Aegis-Flow v1
#Safe cocument processing
# 1. Read file
# 2. check duplicate file
# 3. Check PII
# 4. save SQLite
# 5. Count save and spend

import hashlib
import sqlite3

def make_hash(text : str) -> str:
    """Return a deterministic SHA-256 hexadecimal digest for the given text."""
    return hashlib.sha256(text.encode()).hexdigest()

def check_pii(text: str) -> str:
    """Check text for personally identifiable information."""
    if "@" in text:
        return "Email PII Found"
    digits = ""
    for ch in text:
        if ch.isdigit():
            digits = digits + ch

    if len(digits) >= 10:
        return "Phone PII found"
    else:
        return "Safe"
if __name__ == "__main__":
    print(make_hash("hello"))
    print(make_hash("hello"))
    print(check_pii("hello"))
    print(check_pii("b@text.com"))
    print(check_pii("call 9087654321"))
