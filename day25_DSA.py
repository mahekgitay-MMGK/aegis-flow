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