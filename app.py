from flask import Flask, jsonify, render_template, request
import mysql.connector

app = Flask(__name__)

# =====================================
# 🔹 MySQL CONNECTION
# =====================================
db = mysql.connector.connect(
    host="localhost",
    user="flaskuser",
    password="flask123",
    database="university"
)

cursor = db.cursor(dictionary=True)

# =====================================
# 🔹 HOME
# =====================================
@app.route("/")
def home():
    return "Flask successfully connected to MySQL University DB 🎉"

# =====================================
# ============== STUDENTS ==============
# =====================================

# 🔹 Get all students (API)
@app.route("/students")
def get_students():
    cursor.execute("SELECT * FROM Students")
    return jsonify(cursor.fetchall())

# 🔹 Get single student (for EDIT / SEARCH)
@app.route("/student/<vtu_no>")
def get_single_student(vtu_no):
    cursor.execute(
        "SELECT * FROM Students WHERE vtu_no = %s",
        (vtu_no.strip(),)
    )
    student = cursor.fetchone()

    if student:
        return jsonify(student)
    return jsonify({"error": "Student not found"}), 404

# 🔹 Students page
@app.route("/students-page")
def students_page():
    return render_template("students.html")

# 🔹 Add student
@app.route("/add-student", methods=["POST"])
def add_student():
    data = request.get_json()

    cursor.execute(
        """
        INSERT INTO Students (vtu_no, name, department, age, cgpa, semester)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (
            data["vtu_no"],
            data["name"],
            data["department"],
            data["age"],
            data["cgpa"],
            data["semester"]
        )
    )
    db.commit()
    return jsonify({"message": "Student added successfully!"})

# 🔹 Update student
@app.route("/update-student/<vtu_no>", methods=["PUT"])
def update_student(vtu_no):
    data = request.get_json()

    cursor.execute(
        """
        UPDATE Students
        SET name=%s, department=%s, age=%s, cgpa=%s, semester=%s
        WHERE vtu_no=%s
        """,
        (
            data["name"],
            data["department"],
            data["age"],
            data["cgpa"],
            data["semester"],
            vtu_no
        )
    )
    db.commit()
    return jsonify({"message": "Student updated successfully!"})

# 🔹 Delete student
@app.route("/delete-student/<vtu_no>", methods=["DELETE"])
def delete_student(vtu_no):
    cursor.execute("DELETE FROM Students WHERE vtu_no = %s", (vtu_no,))
    db.commit()
    return jsonify({"message": "Student deleted successfully!"})

# =====================================
# ============== FACULTY ===============
# =====================================

# 🔹 Faculty page
@app.route("/faculty-page")
def faculty_page():
    cursor.execute("SELECT * FROM Faculty")
    faculty = cursor.fetchall()
    return render_template("faculty.html", faculty=faculty)

# 🔹 Faculty API
@app.route("/faculty")
def get_faculty():
    cursor.execute("SELECT * FROM Faculty")
    return jsonify(cursor.fetchall())

# =====================================
# ============== COURSES ===============
# =====================================

# 🔹 Courses page
@app.route("/courses-page")
def courses_page():
    cursor.execute("SELECT * FROM Courses")
    courses = cursor.fetchall()
    return render_template("courses.html", courses=courses)

# 🔹 Courses API
@app.route("/courses")
def get_courses():
    cursor.execute("SELECT * FROM Courses")
    return jsonify(cursor.fetchall())

# =====================================
# 🔹 RUN SERVER (MOST IMPORTANT)
# =====================================
if __name__ == "__main__":
    app.run(debug=True)
