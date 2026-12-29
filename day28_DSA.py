
def is_long(texts: str) -> bool:
    "Return True when text contains more than five characters"
    return len(texts) > 5

def count_long(texts :list[str]) -> int:
    "Returning how much list there"
    count=0
    for text in texts:
        if is_long(text):
            count+=1
    return count
print(is_long("hello"))
print(is_long("how would you know"))
help(is_long)
print(is_long.__doc__)

print(count_long(["hello","b@test.com","Hi","Call 9087654321"]))
help(count_long)
print(count_long.__doc__)


# DSA Question Two 
def get_long(texts: list[str]) ->list[str]:
    "Return list"
    result=[]
    for text in texts:
        if is_long(text):
            result.append(text)
    return result
print(get_long(["hello","a@text.com","hi","call 9087654321"]))
help(get_long)
print(get_long.__doc__)

