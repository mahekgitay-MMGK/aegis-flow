import sqlite3
logs=[('Hi','safe'),('x@y.com','Email PII'),('9087654321','Phone PII'),('Hello','safe')]
count_pii=0
for text, result in logs:
    if result == "Email PII" or result == "Phone PII":
        count_pii += 1
print("Count of PII logs:",count_pii)

safe_text=[]
for text, result in logs:
    if result == "safe":
        safe_text.append(text)
print("Count of safe logs:", len(safe_text))