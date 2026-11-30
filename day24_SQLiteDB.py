'''SQLite Database (SQLiteDB) — Theory

SQLite is a lightweight relational database management system embedded in an application. Unlike client-server databases, it does not require a separate server process. The application uses the SQLite library to read and write a database, usually stored as a single file.

Relational data is organized into tables made up of rows and columns. Tables can be connected through keys: a primary key identifies a row, and a foreign key represents a relationship to another table. Constraints help ensure that stored data follows required rules. Indexes can make lookups faster, though they use extra storage and may slow down changes to indexed data.

SQLite uses SQL (Structured Query Language) to define and query data. It supports common relational features such as tables, views, indexes, constraints, and transactions. Its type system is flexible: values have storage classes, while a column's declared type indicates the kind of values it is intended to hold.

Transactions group operations into a single unit. SQLite provides ACID transaction properties—atomicity, consistency, isolation, and durability—so a group of changes can be committed together or rolled back if it fails. Its journaling and locking mechanisms help protect data and coordinate access. Multiple readers can work concurrently, while writes are coordinated; therefore, SQLite is generally best when an application does not need many simultaneous writers.

SQLite is portable, self-contained, and requires little setup or administration. It is commonly used for local application data, mobile and desktop software, prototypes, and modest workloads. A server-based database may be more suitable when many clients need centralized access, write concurrency is high, or server-side management and scaling are required.'''

'''#Example
import sqlite3
conn=sqlite3.connect("day24.db")
cur=conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS logs(text TEXT, result TEXT)")

cur.execute("INSERT INTO logs VALUES('Hi','safe')")
cur.execute("INSERT INTO logs VALUES('a@test.com','Email PII')")
cur.execute("INSERT INTO logs VALUES('0987654321','phone PII')")
conn.commit()

cur.execute("SELECT * FROM logs")
rows=cur.fetchall()
print("ALL logs:",rows)

cur.execute("SELECT * FROM logs WHERE result ='Email PII'")
rows=cur.fetchall()
print("Email logs:",rows)

conn.close()'''
print("\n\n\n\n\n\n\n")
import sqlite3

conn=sqlite3.connect("day24_task.db")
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