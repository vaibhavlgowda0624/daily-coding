import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE students(
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT
    )
""")

cur.execute("CREATE INDEX idx_student_email ON students(email)")

print("Index created successfully")
conn.close()
