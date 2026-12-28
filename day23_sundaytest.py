#make_hash
import hashlib,re
def make_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()
# Hide PII
def hide_pii(text):
    text = re.sub(r"[a-zA-Z]+@[a-zA-Z]+\.[a-zA-Z]+", "***@gmail.com", text)
    text = re.sub(r"\d{10}", "**********", text)
    return text

# Check PII
def check_pii(text):
    email_pattern = r"[a-zA-Z]+@[a-zA-Z]+\.[a-zA-Z]+"
    phone_pattern = r"\d{10}"
    if re.search(email_pattern, text):
        return "Email PII FOUND"
    elif re.search(phone_pattern, text):
        return "Phone PII FOUND"
    return "Safe"
# Recall old files
with open("day23_suntest.txt", "w", encoding="utf-8") as f:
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

count=0
safe_count=0
total_spend=0
total_save=0
seen=[]
for line in lines:
    line = line.strip()
    h = make_hash(line)
    if h in seen:
        print(line, "---> Duplicate save 0.05")
        count += 1
        total_save = count * 0.05
    else:
        seen.append(h)
        result = check_pii(line)
        hidden = hide_pii(line)
        safe_count += 1
        total_spend = safe_count * 0.05
        print(line, "---> new spend 0.05--", result, "--Hidden", hidden)

print("count", count)
print("safe_count", safe_count)
print("Total save", round(total_save, 2))
print("Total spend", round(total_spend, 2))