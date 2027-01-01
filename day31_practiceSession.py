def is_safe(texts: str) -> bool:
    return "@" not in texts

def count_safe(texts: list[str]) -> int:
    count=0
    for text in texts:
        if is_safe(text):
            count=count+1
    return count