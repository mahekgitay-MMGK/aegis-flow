import day26_module
texts=["hi","a@test.com",9087654331]

for t in texts:
    h=day26_module.make_hash(t)
    result=day26_module.check_pii(t)
    hidden=day26_module.hide_pii(t)
    print(f"Original: {t}, Hash: {h}, PII Check: {result}, Hidden: {hidden}")
import day26_module
texts=["hi","a@test.com",9087654331]

for t in texts:
    h=day26_module.make_hash(t)
    result=day26_module.check_pii(t)
    hidden=day26_module.hide_pii(t)
    print(f"Original: {t}, Hash: {h}, PII Check: {result}, Hidden: {hidden}")

import day26_module

f=open("day26_mini.txt","w")
f.write("hi\n")
f.write("a@test.com\n")
f.write("9087654331\n")
f.close()

f=open("day26_mini.txt","r")
lines=f.readlines()
f.close()

seen=[]
total_spend=0
total_saved=0
for line in lines:
    line=line.strip()
    if line in seen:
        print(line,"is a duplicate")
        total_saved+=0.05
    else:
        seen.append(line)
        result=day26_module.check_pii(line)
        hidden=day26_module.hide_pii(line)
        print(f"Original: {line}, PII Check: {result}, Hidden: {hidden}")
        total_spend+=0.05
print(f"Total spend: ${total_spend:.2f}, Total saved: ${total_saved:.2f}")
import day26_module

f=open("day26_mini.txt","w")
f.write("hi\n")
f.write("a@test.com\n")
f.write("9087654331\n")
f.close()

f=open("day26_mini.txt","r")
lines=f.readlines()
f.close()

seen=[]
total_spend=0
total_saved=0
for line in lines:
    line=line.strip()
    if line in seen:
        print(line,"is a duplicate")
        total_saved+=0.05
    else:
        seen.append(line)
        result=day26_module.check_pii(line)
        hidden=day26_module.hide_pii(line)
        print(f"Original: {line}, PII Check: {result}, Hidden: {hidden}")
        total_spend+=0.05
print(f"Total spend: ${total_spend:.2f}, Total saved: ${total_saved:.2f}")