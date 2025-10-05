# app.py
from flask import Flask, request, jsonify
from db import get_db_connection

app = Flask(__name__)

# CREATE
@app.route("/students", methods=["POST"])
def create_student():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO studentInfo 
        (code_module, code_presentation, id_student, gender, region, highest_education, 
         imd_band, age_band, num_of_prev_attempts, studied_credits, disability, final_result)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    values = (
        data["code_module"], data["code_presentation"], data["id_student"],
        data["gender"], data["region"], data["highest_education"],
        data["imd_band"], data["age_band"], data["num_of_prev_attempts"],
        data["studied_credits"], data["disability"], data["final_result"]
    )
    cursor.execute(sql, values)
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Student created successfully!"}), 201


# READ
@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM studentInfo LIMIT 20")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(students)


# UPDATE
@app.route("/students/<int:id_student>", methods=["PUT"])
def update_student(id_student):
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = """
        UPDATE studentInfo
        SET gender=%s, region=%s, highest_education=%s,
            imd_band=%s, age_band=%s, num_of_prev_attempts=%s,
            studied_credits=%s, disability=%s, final_result=%s
        WHERE id_student=%s
    """
    values = (
        data["gender"], data["region"], data["highest_education"],
        data["imd_band"], data["age_band"], data["num_of_prev_attempts"],
        data["studied_credits"], data["disability"], data["final_result"],
        id_student
    )
    cursor.execute(sql, values)
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Student updated successfully!"})


# DELETE
@app.route("/students/<int:id_student>", methods=["DELETE"])
def delete_student(id_student):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM studentInfo WHERE id_student=%s", (id_student,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Student deleted successfully!"})


if __name__ == "__main__":
    app.run(debug=True)
