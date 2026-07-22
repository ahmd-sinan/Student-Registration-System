import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

DEPARTMENTS = ["BCA", "BSc CS", "BCom", "BA English"]

COURSES = [
    "C Programming",
    "Python Programming",
    "Web Development",
    "Database Systems",
    "Cloud Computing",
    "Linux Essentials"
]

# Helper function to connect to the DB safely
def get_db_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row  # This enables the registrant["name"] dictionary syntax!
    return conn

# Auto-builds the table if it doesn't exist yet
def init_db():
    db = get_db_connection()
    db.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)
    db.commit()
    db.close()

# Run the table builder when the app starts
init_db()

@app.route("/")
def index():
    return render_template("index.html", courses= COURSES, departments=DEPARTMENTS)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return redirect("/")
    
    name = request.form.get("name")
    department = request.form.get("department")
    courses = request.form.getlist("course")

    # Validation
    if not name:
        return render_template("error.html", message="Name is required!")
    if not department:
        return render_template("error.html", message="Department is required!")
    if not courses:
        return render_template("error.html", message="At least one course must be selected!")
    for course in courses:
        if course not in COURSES:
            return render_template("error.html", message="Invalid course selection!")

    # Insert the student into the database
    db = get_db_connection()
    for course in courses:
        db.execute("INSERT INTO students (name, department, course) VALUES (?, ?, ?)", (name, department, course))
    db.commit()
    db.close()

    return redirect("/registrants")

@app.route("/deregister", methods=["GET", "POST"])
def deregister():
    if request.method == "POST":
        id = request.form.get("id")
        
        if not id:
            return render_template("error.html", message="Student ID is required for deregistration!")
        
        db = get_db_connection()
        db.execute("DELETE FROM students WHERE id = ?", (id,))
        db.commit()
        db.close()
        
        return redirect("/registrants")

    db = get_db_connection()
    students = db.execute("SELECT * FROM students").fetchall()
    db.close()

    return render_template("deregister.html", students=students)

@app.route("/registrants")
def registrants():
    db = get_db_connection()
    # Fetch all data and close connection
    students = db.execute("SELECT * FROM students").fetchall()
    db.close()

    return render_template("registrants.html", students=students)

