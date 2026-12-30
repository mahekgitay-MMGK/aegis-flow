def is_safe(texts: str) ->bool:
    "if there not @ is true otherwise false"
    return "@" not in texts
if __name__ =="__main__":
    print(is_safe("Hello"))
    print(is_safe("b@text.com"))
help(is_safe)
print(is_safe.__doc__)        
print(is_safe.__doc__)   