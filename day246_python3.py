@app.route("/students", methods=["GET"])
def get_students():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, name FROM students ORDER BY id"
        ).fetchall()

    students = [dict(row) for row in rows]

    return jsonify(students)
