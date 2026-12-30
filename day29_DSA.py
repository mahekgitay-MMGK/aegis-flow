
def unsafe_texts(texts: list[str]) ->list[str]:
    """Returning unsafe texts"""
    unsafe=[]
    

    for text in texts:
        if "@" in text:
            unsafe.append(text)
    return unsafe
print(unsafe_texts(["Hello","b@text.com","hi","a@text.com"]))

## DSA 2nd question

def first_unsafe(texts: list[str]) -> str:
    result=[]
    for text in texts:
        if "@" in text:
            result.append(text)
        else:
            return ""
    return result
print(first_unsafe(["Hello","b@text.com","hi","a@text.com"]))
print(first_unsafe(["hello","hi"]))