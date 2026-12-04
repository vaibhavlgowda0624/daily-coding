from flask import request

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}
    name = data.get("name")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name required"}), 400

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO students(name) VALUES(?)",
            (name.strip(),)
        )

    return jsonify({
        "message": "Student added",
        "id": cursor.lastrowid
    }), 201
