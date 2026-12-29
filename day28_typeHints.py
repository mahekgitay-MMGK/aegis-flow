"""
Type hints describe the expected data type of variables, parameters, and return values.
They improve readability and help static analysis tools detect type-related errors.
Python type hints do not enforce types at runtime; annotations can be checked and
interpreted by tools such as IDEs and type checkers. Basic hints include int, float,
str, bool, list, tuple, dict, and set. Use list[int], dict[str, int], Optional[T],
Union[T, U], and Literal for more specific annotations. The any type accepts any value,
while the Any type disables static type checking for that value.
"""
# Example
def hiden_pii(test: str) ->str:
    return

#Task 1
def greet(name : str) ->str:
    """Return a greeting for the given name."""
    return "Hi " + name

def add(a: int,b : int) -> int:
    return a+b

print(greet("Mahek"))
print(add(2,3))

# Mini project
def count_texts(texts: list[str]) -> int:
    """Return the number of strings in a list."""
    return len(texts)


print(count_texts(["hello", "hi", "b@test.com"]))

# Task 2

def is_long(text: str) -> bool:
    """Return True when text contains more than five characters."""
    return len(text) > 5

print(is_long("hello"))   
print(is_long("b@text.com"))   
help(count_texts)
print(count_texts.__doc__)

# MINI project 2

def get_safe(texts: list[str]) -> list[str]:
    """Return strings that do not contain an @ symbol."""
    return [text for text in texts if "@" not in text]
    

print(get_safe(["hello", "b@text.com", "hi"]))
help(get_safe)
print(get_safe.__doc__)