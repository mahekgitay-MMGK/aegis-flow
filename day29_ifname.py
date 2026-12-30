# Theory of if __name__ == "__main__":
#
# Every Python file has a special variable called __name__.
# - When the file is run directly, Python sets __name__ to "__main__".
# - When the file is imported as a module, Python sets __name__ to its filename.
#
# The code inside this block runs only when the file is executed directly,
# not when it is imported by another Python file.


# Example

def greet(name: str)-> str:
    """Return greeting"""
    return "hi"+ name

if __name__=="__main__":
    print(greet("Mahek"))
    print("File run by it's-self")
    help(greet)
    print(greet.__doc__)

#Task

def is_safe(texts: str) ->bool:
    "if there not @ is true otherwise false"
    text=[]
    for text in texts:
        if "@" not in text:
            return text
print(is_safe("Hello"))
print(is_safe("b@text.com"))
help(is_safe)
print(is_safe.__doc__)        