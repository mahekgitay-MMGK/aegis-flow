#Aegis-Flow v1
#Safe cocument processing
# 1. Read file
# 2. check duplicate file
# 3. Check PII
# 4. save SQLite
# 5. Count save and spend
# This is our first version of Aegis-Flow project.

import hashlib
import re
import sqlite3


def make_hash(text : str) -> str:
    """Return a deterministic SHA-256 hexadecimal digest for the given text."""
    return hashlib.sha256(text.encode()).hexdigest()

def check_pii(text: str) -> str:
    """Check text for personally identifiable information."""
    if "@" in text:
        return "Email PII Found"
    digits = ""
    for ch in text:
        if ch.isdigit():
            digits = digits + ch

    if len(digits) >= 10:
        return "Phone PII Found"
    else:
        return "Safe"

def hide_pii(text: str) -> str:
    """Return text with personally identifiable information hidden."""
    text=re.sub(r"[a-z]+@[a-z]+\.[a-z]+","***@***",text)
    text=re.sub(r"\d{10}","**********",text)
    return text

def process(texts : list[str]) -> None:
    """Process a collection of text values safely."""
    seen=[]
    save=0
    spend=0
    for text in texts:
        h=make_hash(text)
        if h in seen:
            print(text, "Duplicate save 0.05")
            save=save + 0.05
        else:
            seen.append(h)
            result= check_pii(text)
            print(hide_pii(text),result,"Spend 0.05")
            spend=spend +0.05
            save_log(hide_pii(text),result)
    print("Total save",round(save,2))
    print("Total spend",round(spend,2))

def save_log(text : str, result: str) -> None:
    """Save a text value to the application log."""
    conn=sqlite3.connect("aegis.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS logs(text TEXT, result TEXT)")
    cur.execute("INSERT INTO logs VALUES(?,?)",(text, result))
    conn.commit()
    conn.close()
if __name__ == "__main__":
    print(make_hash("hello"))
    print(make_hash("hello"))
    print(check_pii("hello"))
    print(check_pii("b@text.com"))
    print(check_pii("call 9087654321"))
    print(hide_pii("b@text.com"))
    print(hide_pii("call 9087654321"))
    (process(["hello","b@text.com","hello","call 9087654321"]))
    help(make_hash)
    help(check_pii)
    help(hide_pii)
print(make_hash.__doc__)
print(check_pii.__doc__)
print(hide_pii.__doc__)

"""
So today day 30 we complete our first part of Aegis-Flow project.
Now we are gonna make another version that is agent.
"""