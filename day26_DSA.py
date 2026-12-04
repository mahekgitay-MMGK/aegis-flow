import day26_module
list=["a","b","a","d","c","b"]
seen=[]
total_spend=0
total_saved=0
for line in list:
    h=day26_module.make_hash(line)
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
list=["a","b","a","d","c","b"]
seen=[]
total_spend=0
total_saved=0
for line in list:
    h=day26_module.make_hash(line)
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