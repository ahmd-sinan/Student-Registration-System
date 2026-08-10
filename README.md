# Student Registration System
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)

A robust, full-stack web application designed to handle student course registrations efficiently. Built entirely from scratch using **Python (Flask)** and **SQLite3**, this project demonstrates a complete MVC (Model-View-Controller) architecture, seamless database integration, and dynamic HTML rendering.

---

## ✨ Key Features
- **Dynamic Registration:** Users can input their Name, select their Department (e.g., BCA, BSc CS), and enroll in multiple Courses simultaneously.
- **Native Database Management:** Utilizes Python's standard `sqlite3` library to safely store, retrieve, and execute database queries—no third-party ORMs required.
- **Live Registrants Dashboard:** Displays all registered students in a dynamically generated Jinja2 HTML table.
- **Deregistration System:** Secure `POST` routing to safely remove specific student records from the database.
- **Validation & Error Handling:** Custom error pages and backend server validation to prevent empty submissions and block unauthorized HTTP methods.

---

## Tech Stack
* **Backend:** Python 3, Flask Web Framework
* **Database:** SQLite3 (Standard Library)
* **Frontend:** HTML5, CSS3 (Flexbox for UI alignment), Jinja2 Templating
* **Architecture:** MVC (Model-View-Controller)

---

## 📂 Project Structure

```text
Student-Registration-System/
│
├── app.py                 # Main Python Flask application & routing logic
├── requirements.txt       # Project dependencies (Flask)
├── .gitignore             # Git ignore rules for clean commits
├── README.md              # Project documentation
│
├── static/                # Static assets folder
│   └── error.png          # Graphic used on the custom error page
│
└── templates/             # HTML Jinja2 templates (View layer)
    ├── layout.html        # Base HTML structure shared across all pages
    ├── index.html         # Homepage and Student Registration form
    ├── registrants.html   # Live data table of all registered students
    ├── deregister.html    # Secure deletion interface
    └── error.html         # Custom validation and error handling UI
```

---

##  Installation & Local Setup

To run this project on your local machine, follow these steps:

**1. Clone the repository:**
```bash
git clone [https://github.com/ahmd-sinan/Student-Registration-System.git](https://github.com/ahmd-sinan/Student-Registration-System.git)
cd Student-Registration-System
```

**2. Install dependencies:**

Ensure Python is installed, then install the Flask framework:
```Bash
pip install Flask
```

**3. Run the application:**
```Bash
python -m flask run
```

**4. Access the Web App:**

Open your web browser and navigate to: http://127.0.0.1:5000/


**Note:** The SQLite database (`students.db`) and its required tables will automatically generate upon running the app for the first time thanks to the built-in `init_db()` auto-build function!
:D

## Developed By
***Ahamed Sinan***
- *⭐ If you found this project helpful or interesting, feel free to drop a star on the repository!*
