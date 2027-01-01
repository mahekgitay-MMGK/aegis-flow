def is_safe(texts: str) -> bool:
    return "@" not in texts

def count_safe(texts: list[str]) -> int:
    count=0
    for text in texts:
        if is_safe(text):
            count=count+1
    return count

def unsafe_count(texts : list[str]) -> int:
    """let's count unsafe count """
    unsafe=0
    for text in texts:
        if not is_safe(text):
            unsafe=unsafe+1
    return unsafe


if __name__ == "__main__":
    print(is_safe("Hello "))
    print(unsafe_count(["hello","b@test.com","hi","a@text.com"]))
    print(count_safe(["hello","b@test.com","hi"]))