import re,sqlite3

def hide_pii(text):
    text=re.sub(r"[a-z]+@[a-z]+\.[a-z]+","***@gmail.com",text)
    text=re.sub(r"\d{10}","***********",text)
    return text
f=open("day24_miniProject.txt","w")
f.write("hello\n")
f.write("a@test.com\n")
f.write("0987654321\n")
f.close()

f=open("day24_miniProject.txt","r")
lines=f.readlines()
f.close()

conn=sqlite3.connect("day24_miniProject.db")
cur=conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS logs (text TEXT,result TEXT)")
for line in lines:
    line=line.strip()
    Hidden=hide_pii(line)
    cur.execute("INSERT INTO logs VALUES(?,?)",(line,Hidden))
conn.commit()

cur.execute("SELECT * FROM logs")
print("ALL logs:",cur.fetchall())
conn.close()
    
    