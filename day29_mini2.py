def is_safe(texts: str) ->bool:
    "if there not @ is true otherwise false"
    return "@" not in texts
print(is_safe("Hello"))
print(is_safe("b@text.com"))
help(is_safe)
print(is_safe.__doc__)        
print(is_safe.__doc__)   
def safe_count(texts:list[str]) -> int:
    """Returning count """
    count=0
    for text in texts:
        if is_safe(text):
            count+=1
    return count

if __name__=="__main__":
    print(safe_count(["Hello","b@text.com","hi"]))

help(safe_count)
print(safe_count.__doc__)        