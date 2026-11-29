#make_hash
import hashlib,re
def make_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()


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

