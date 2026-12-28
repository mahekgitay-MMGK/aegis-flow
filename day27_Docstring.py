"""
Theory: A docstring is a string literal placed at the beginning of a module,
class, function, or method. It documents the purpose and usage of the code,
and it can be accessed through Python's ``__doc__`` attribute or the
``help()`` function.
"""
#Example

import hashlib,re
def make_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

def hide_pii(text):
    """Hide email and phone number PII."""
    # Hide email addresses
    text = re.sub(r'[\w\.-]+@[\w\.-]+', '[EMAIL]', text)
    # Hide phone numbers
    text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE]', text)
    return text  

def check_pii(text):
    """Check for email and phone number PII."""
    # Check for email addresses
    email_pattern = r'[\w\.-]+@[\w\.-]+'
    # Check for phone numbers
    phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    
    if re.search(email_pattern, text):
        return "EMAIL pii FOUND "
    elif re.search(phone_pattern, text):
        return "PHONE pii FOUND "
    else:
        return " safe"
    