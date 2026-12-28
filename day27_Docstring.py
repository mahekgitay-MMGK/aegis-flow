"""
Theory: A docstring is a string literal placed at the beginning of a module,
class, function, or method. It documents the purpose and usage of the code,
and it can be accessed through Python's ``__doc__`` attribute or the
``help()`` function.
"""
#Example

import hashlib,re

def make_hash(text):
    """Generate a SHA-256 hash for the given text."""
    return hashlib.sha256(text.encode()).hexdigest()
def check_pii(text):
    """Check for email and phone number PII."""
    email_pattern=r"[a-z]+@[a-z]+\.[a-z]+"
    phone_pattern=r"\d{10}"
    if re.search(email_pattern,text):
        return "Email PII FOUND"
    elif re.search(phone_pattern,text):
        return "Phone PII FOUND"
    else:
        return "Safe"

files=[
    "hello",
    "a@test.com",
    "b@test.com",
    "call 9008",
    "call 1234567890",
    "b@test.com",
    "hello"
]

for file in files:
    print(f"Text: {file}")
    print(f"Hash: {make_hash(file)}")
    print(f"PII Check: {check_pii(file)}")
    print("---")
help(make_hash)
help(check_pii)
print(check_pii.__doc__)

