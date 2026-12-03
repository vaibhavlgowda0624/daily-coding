import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("CREATE TABLE accounts(name TEXT, balance INTEGER)")
cur.execute("INSERT INTO accounts VALUES('A', 5000)")
cur.execute("INSERT INTO accounts VALUES('B', 2000)")

try:
    cur.execute("BEGIN")
    cur.execute("UPDATE accounts SET balance = balance - 500 WHERE name = 'A'")
    cur.execute("UPDATE accounts SET balance = balance + 500 WHERE name = 'B'")
    conn.commit()
    print("Transfer completed")
except sqlite3.Error:
    conn.rollback()
    print("Transaction failed")

print(cur.execute("SELECT * FROM accounts").fetchall())
conn.close()
