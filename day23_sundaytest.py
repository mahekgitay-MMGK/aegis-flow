#make_hash
import hashlib,re
def make_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()
# Hidden PII
def hide_pii(text):
    text=re.sub(r"[a-z]+@[a-z]+\.[a-z]+","***@gmail.com",text)
    text=re.sub(r"\d{10}","**********",text)
    return text
# Check PII
def check_pii(text):
    email_pattern=r"[a-z]+@[a-z]+\.[a-z]+"
    phone_pattern=r"\d{10}"
    if re.search(email_pattern,text):
        return "Email PII FOUND"
    elif re.search(phone_pattern,text):
        return "Phone PII FOUND"
    else:
        "safe"
#Recall old files
f=open("day23_sunTest.txt","w")
f.write("Hi\n")
f.write("a@test.com\n")
f.write("Hi\n")

f.close()

#file read
f=open("day23_suntest.txt","r")
lines=f.readlines()
f.close()

