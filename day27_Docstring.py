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

    