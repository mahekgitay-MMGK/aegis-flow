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