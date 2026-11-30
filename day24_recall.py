import hashlib,re
def make_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()
#Hidden pii
def hide_pii(text):
    text=re.sub(r"[a-z]+@[a-z]+\.[a-z]+","***@gmail.com",text)
    text=re.sub(r"\d{10}","**********",text)
    return text
#Check PII
def check_pii(text):
    email_pattern=r"[a-z]+@[a-z]+\.[a-z]+"
    phone_pattern=r"\d{10}"
    if re.search(email_pattern,text):
        return "Email PII found"
    elif re.search(phone_pattern,text):
        return "Phone PII FOUND"
    else:
        return "safe"
# Make file
f=open("day24_Recall.txt","w")
f.write("Hi\n")
f.write("a@test.com\n")
f.write("Hi\n")
f.write("0987654321\n")
f.write("99909\n")

f.close()

#file read
f=open("day23_suntest.txt","r")
lines=f.readlines()
f.close()

seen=[]
# loop
for line in lines:
    line=line.strip()
    h=make_hash(line)
    if h in seen:
        print(line,"--> Duplicate")
    else:
        seen.append(h)
        result=check_pii(line)
        hidden=hide_pii(line)
        print(line,"-->New ",result,"Hidden",hidden)