# Try-Except Theory

# Exception handling allows a program to respond to errors gracefully.
#
# try block:
#   Contains statements that might raise an exception.
#
# except block:
#   Handles a matching exception raised in the try block. Multiple
#   except blocks can handle different exception types.
#
# else block:
#   Runs only when the try block completes without an exception.
#
# finally block:
#   Always runs after try/except processing, whether an exception occurred
#   or not. It is commonly used for cleanup, such as closing a file.
#
# Flow summary:
# - An exception in try transfers control to a matching except block.
# - If try succeeds, except is skipped and else runs.
# - finally runs in either case.

#Example:
try:
    x=10/0
    print(x)
except:
    print("cannot divide by zero - using 0")
    x = 0
    print(x)

## Task
try:
    f=open("day25_tryExcept.txt","r")
    print("File opened successfully")
    f.close()
except:
    print("Error opening file")
    f=open("day25_tryExcept.txt","w")
    f.write("hello\n")
    f.close()
    print("File created successfully")
try:
    x=10/0
    print(x)
except:
    print("cannot divide by zero - using 0")
    x = 0
    print(x)

### MINI PROJECT
import re
def hide_pii(text):
    text=re.sub(r"[a-z]+@[a-z]+\.[a-z]+","***@gmail.com",text)
    text=re.sub(r"\d{10}","**********",text)
    return text

try:
    f=open("day25_project.txt","r")
    lines=f.readlines()
    f.close()
    
except:
    f=open("day25_Project.txt","w")
    f.write("hi\n")
    f.write("x@y.com\n")
    f.write("9999999999\n")
    f.write("hi\n")
    f.write("1111\n")
    f.close()
    lines=["hi","x@y.com","9999999999","hi","1111"]
for line in lines:
    line=line.strip()
    hidden=hide_pii(line)
    print(line,"Hidden-->",hidden)

# Summary: The examples use try/except to handle errors, create files when
# they are missing, and use regular expressions to mask email addresses and
# 10-digit phone numbers before printing each line.

import re
def hide_pii(text):
    text=re.sub(r"[a-z]+@[a-z]+\.[a-z]+","***@gmail.com",text)
    text=re.sub(r"\d{10}","**********",text)
    return text

try:
    f=open("day25_miniProject.txt","r")
    lines=f.readlines()
    f.close()
    
except:
    f=open("day25_miniProject.txt","w")
    f.write("hi\n")
    f.write("a@test.com\n")
    f.write("9087654321\n")
    f.write("hi\n")
    f.write("Hello\n")
    f.close()
    lines=["hi","a@test.com","9087654321","hi","Hello"]
for line in lines:
    line=line.strip()
    hidden=hide_pii(line)
    print(line,"Hidden-->",hidden)

