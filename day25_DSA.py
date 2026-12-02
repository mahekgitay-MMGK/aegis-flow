try:
    f=open("day25_dsa.txt","r")
    lines=f.readlines()
    f.close()
    print("Count:", len(lines))
    print("File found")
    
except:
    print("File not found")
    f=open("day25_dsa.txt","w")
    f.write("hi\n")
    f.write("a@test.com\n")
    f.write("9087654321\n")
    f.write("hi\n")
    f.write("Hello\n")
    f.close()



try:
    f=open("day25_dsa.txt","r")
    lines=f.readlines()
    f.close()
    print("File found")
    
except:
    print("File not found")
    f=open("day25_dsa.txt","w")
    f.write("hi\n")
    f.write("a@test.com\n")
    f.write("9087654321\n")
    f.write("hi\n")
    f.write("Hello\n")
    f.close()

import hashlib
def make_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()
try:
    f=open("day25_dsa.txt","r")
    lines=f.readlines()
    f.close()
    print("File found")
    
except:
    print("File not found")
    f=open("day25_dsa.txt","w")
    f.write("hi\n")
    f.write("a@test.com\n")
    f.write("9087654321\n")
    f.write("hi\n")
    f.write("Hello\n")
    f.close()
seen = []
new_count = 0
dup_count = 0
for line in lines:
    line = line.strip()
    h = make_hash(line)
    if h in seen:
        dup_count = dup_count + 1
    else:
        seen.append(h)
        new_count = new_count + 1

print("NEW:", new_count)
print("DUPLICATE:", dup_count)