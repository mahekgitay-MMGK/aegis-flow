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
if __name__ == "__main__":
    print(make_hash("Hello"))
    print(make_hash("hello"))
