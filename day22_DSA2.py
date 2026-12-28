
data=["Mahek 90876543221","Ravi 9123456780","No phone here","Sahil 9876543210","done"]
count=0
for line in data:
    for ch in line:
        if ch.isdigit():
            count+=1
        
            break
print("Phone lines:",count)