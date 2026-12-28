
data=["Mahek 90876543221","Ravi 9123456780","Sahil 9876543210","Anjali 9876543211","Rohit 9876543212","Priya 9876543213","Amit 9876543214","Neha 9876543215","Karan 9876543216","Simran 9876543217"]
count=0
for i in data:
    if i.isdigit():
        count += 1
print(count)