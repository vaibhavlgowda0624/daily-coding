import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("CREATE TABLE departments(id INTEGER, name TEXT)")
cur.execute("CREATE TABLE employees(name TEXT, department_id INTEGER)")

cur.execute("INSERT INTO departments VALUES(1, 'IT')")
cur.execute("INSERT INTO employees VALUES('Rahul', 1)")

cur.execute("""
    SELECT employees.name, departments.name
    FROM employees
    JOIN departments
    ON employees.department_id = departments.id
""")

print(cur.fetchall())
conn.close()
