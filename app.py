from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
import joblib
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

# Load trained ML model
model = joblib.load("placement_model.pkl")

app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY")

# MySQL Database Connection
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor = db.cursor()

        query = """
        SELECT id, name, email, role
        FROM users
        WHERE email=%s AND password=%s
        """

        cursor.execute(query, (email, password))
        user = cursor.fetchone()
        cursor.close()

        if user:
            session["user_id"] = user[0]
            session["name"] = user[1]
            session["email"] = user[2]

            return redirect(url_for("dashboard"))

        else:
            return "Invalid email or password!"

    return render_template("login.html")



# Dashboard Page
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    cursor = db.cursor(dictionary=True)

    query = """
    SELECT
        cgpa,
        internship,
        projects,
        backlogs,
        placement,
        coding_skills,
        dsa_score,
        aptitude_score,
        communication_skills,
        ml_knowledge,
        system_design
    FROM students
    WHERE user_id = %s
    """

    cursor.execute(query, (session["user_id"],))
    student = cursor.fetchone()
    cursor.close()

    prediction = None
    recommendations = []

    if student:
        input_data = pd.DataFrame([{
            "cgpa": student["cgpa"],
            "internships": student["internship"],
            "projects_count": student["projects"],
            "backlogs": student["backlogs"],
            "coding_skills": student["coding_skills"],
            "dsa_score": student["dsa_score"],
            "aptitude_score": student["aptitude_score"],
            "communication_skills": student["communication_skills"],
            "ml_knowledge": student["ml_knowledge"],
            "system_design": student["system_design"]
        }])

        result = model.predict(input_data)[0]

        if result == 1:
            prediction = "Likely to be Placed"
        else:
            prediction = "Unlikely to be Placed"


        # Placement Improvement Suggestions

        if student["cgpa"] < 7:
            recommendations.append(
                "Improve your CGPA by focusing on academic subjects."
            )

        if student["backlogs"] > 0:
            recommendations.append(
                "Clear your pending backlogs as soon as possible."
            )

        if student["coding_skills"] < 6:
            recommendations.append(
                "Improve coding skills by practicing Python or Java regularly."
            )

        if student["dsa_score"] < 6:
            recommendations.append(
                "Practice Data Structures and Algorithms on LeetCode."
            )

        if student["aptitude_score"] < 60:
            recommendations.append(
                "Improve aptitude through regular quantitative and logical reasoning practice."
            )

        if student["communication_skills"] < 6:
            recommendations.append(
                "Practice communication skills and participate in mock interviews."
            )

        if student["ml_knowledge"] < 6:
            recommendations.append(
                "Strengthen Machine Learning fundamentals and build practical projects."
            )

        if student["system_design"] < 6:
            recommendations.append(
                "Learn system design fundamentals and understand basic architecture."
            )

        if student["internship"] == 0:
            recommendations.append(
                "Try to gain practical experience through internships."
            )

        if student["projects"] < 2:
            recommendations.append(
                "Build more real-world projects to strengthen your portfolio."
            )

        if not recommendations:
            recommendations.append(
                "Great work! Keep improving your skills and preparing for placement interviews."
            )
    # Fetch Prediction History
    history_cursor = db.cursor(dictionary=True)

    history_cursor.execute("""
        SELECT cgpa, prediction, created_at
        FROM prediction_history
        WHERE user_id = %s
        ORDER BY created_at DESC
    """, (session["user_id"],))

    prediction_history = history_cursor.fetchall()
    history_cursor.close()


    return render_template(
        "dashboard.html",
        name=session["name"],
        email=session["email"],
        student=student,
        prediction=prediction,
        recommendations=recommendations,
        prediction_history=prediction_history
    )


# Academic Details Page
@app.route("/academic-details", methods=["GET", "POST"])
def academic_details():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        cgpa = request.form["cgpa"]
        internship = request.form["internship"]
        projects = request.form["projects"]
        backlogs = request.form["backlogs"]

        coding_skills = request.form["coding_skills"]
        dsa_score = request.form["dsa_score"]
        aptitude_score = request.form["aptitude_score"]
        communication_skills = request.form["communication_skills"]
        ml_knowledge = request.form["ml_knowledge"]
        system_design = request.form["system_design"]

        cursor = db.cursor()

        query = """
        INSERT INTO students (
            user_id, name, cgpa, internship, projects, backlogs,
            coding_skills, dsa_score, aptitude_score,
            communication_skills, ml_knowledge, system_design
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)

        ON DUPLICATE KEY UPDATE
            cgpa = VALUES(cgpa),
            internship = VALUES(internship),
            projects = VALUES(projects),
            backlogs = VALUES(backlogs),
            coding_skills = VALUES(coding_skills),
            dsa_score = VALUES(dsa_score),
            aptitude_score = VALUES(aptitude_score),
            communication_skills = VALUES(communication_skills),
            ml_knowledge = VALUES(ml_knowledge),
            system_design = VALUES(system_design)
        """

        cursor.execute(query, (
            session["user_id"],
            session["name"],
            cgpa,
            internship,
            projects,
            backlogs,
            coding_skills,
            dsa_score,
            aptitude_score,
            communication_skills,
            ml_knowledge,
            system_design
        ))


        db.commit()
        cursor.close()

        # Generate prediction using updated academic details
        input_data = pd.DataFrame([{
            "cgpa": float(cgpa),
            "internships": int(internship),
            "projects_count": int(projects),
            "backlogs": int(backlogs),
            "coding_skills": float(coding_skills),
            "dsa_score": float(dsa_score),
            "aptitude_score": float(aptitude_score),
            "communication_skills": float(communication_skills),
            "ml_knowledge": float(ml_knowledge),
            "system_design": float(system_design)
        }])

        result = model.predict(input_data)[0]

        if result == 1:
            prediction = "Likely to be Placed"
        else:
            prediction = "Unlikely to be Placed"

        # Save prediction history
        history_cursor = db.cursor()

        history_cursor.execute("""
            INSERT INTO prediction_history (user_id, cgpa, prediction)
            VALUES (%s, %s, %s)
        """, (
            session["user_id"],
            float(cgpa),
            prediction
        ))

        db.commit()
        history_cursor.close()

        return redirect(url_for("dashboard"))
        cursor = db.cursor(dictionary=True)

    student_cursor = db.cursor(dictionary=True)

    student_cursor.execute("""
        SELECT *
        FROM students
        WHERE user_id = %s
    """, (session["user_id"],))

    student = student_cursor.fetchone()
    student_cursor.close()

    return render_template("academic_details.html", student=student)




# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Check password
        if password != confirm_password:
            return "Passwords do not match!"

        # Insert user into database
        cursor = db.cursor()

        query = """
        INSERT INTO users (name, email, password)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, email, password))
        db.commit()

        cursor.close()

        return "Registration successful!"

    return render_template("register.html")




    # Logout
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# Student Profile
@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "profile.html",
        name=session["name"],
        email=session["email"]
    )

# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True, port=5001)