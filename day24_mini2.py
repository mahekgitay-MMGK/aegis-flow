import sqlite3

conn=sqlite3.connect("day24_mini2.db")
cur=conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS logs (text TEXT,result TEXT)")

cur.execute("INSERT INTO logs VALUES('Hi','safe')")
cur.execute("INSERT INTO logs VALUES('x@y.com','Email PII')")
cur.execute("INSERT INTO logs VALUES('9087654321','Phone PII')")
conn.commit()

cur.execute("SELECT * FROM logs")
rows=cur.fetchall()
print("All Log",rows)

cur.execute("SELECT* FROM logs WHERE result='Email PII'")
rows=cur.fetchall()
print("Email logs",rows)
conn.close()