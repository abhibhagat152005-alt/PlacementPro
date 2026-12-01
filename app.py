from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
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
        SELECT id, name, email, role, password
        FROM users
        WHERE email=%s
        """

        cursor.execute(query, (email,))
        user = cursor.fetchone()

        password_is_valid = False

        if user:
            stored_password = user[4]

            # Verify a hashed password
            try:
                password_is_valid = check_password_hash(
                    stored_password, password
                )
            except (ValueError, TypeError):
                password_is_valid = False

            # Support existing accounts with old plain-text passwords
            if not password_is_valid and stored_password == password:

                hashed_password = generate_password_hash(password)

                cursor.execute("""
                    UPDATE users
                    SET password=%s
                    WHERE id=%s
                """, (hashed_password, user[0]))

                db.commit()
                password_is_valid = True

        cursor.close()

        if user and password_is_valid:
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


# academic_details()

@app.route("/academic-details", methods=["GET", "POST"])
def academic_details():

    # Check whether the user is logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Fetch existing student details
    student_cursor = db.cursor(dictionary=True)

    student_cursor.execute("""
        SELECT *
        FROM students
        WHERE user_id = %s
    """, (session["user_id"],))

    student = student_cursor.fetchone()
    student_cursor.close()

    if request.method == "POST":

        # Get form values
        cgpa = request.form.get("cgpa")
        internship = request.form.get("internship")
        projects = request.form.get("projects")
        backlogs = request.form.get("backlogs")

        coding_skills = request.form.get("coding_skills")
        dsa_score = request.form.get("dsa_score")
        aptitude_score = request.form.get("aptitude_score")
        communication_skills = request.form.get("communication_skills")
        ml_knowledge = request.form.get("ml_knowledge")
        system_design = request.form.get("system_design")

        # Convert input values into numbers
        try:
            cgpa = float(cgpa)
            internship = int(internship)
            projects = int(projects)
            backlogs = int(backlogs)

            coding_skills = float(coding_skills)
            dsa_score = float(dsa_score)
            aptitude_score = float(aptitude_score)
            communication_skills = float(communication_skills)
            ml_knowledge = float(ml_knowledge)
            system_design = float(system_design)

        except (ValueError, TypeError):
            return render_template(
                "academic_details.html",
                student=student,
                error="Please enter valid numeric values!"
            ), 400

        # Validate CGPA
        if not 0 <= cgpa <= 10:
            return render_template(
                "academic_details.html",
                student=student,
                error="CGPA must be between 0 and 10!"
            ), 400

        # Validate internships, projects and backlogs
        if internship < 0 or projects < 0 or backlogs < 0:
            return render_template(
                "academic_details.html",
                student=student,
                error="Internships, projects and backlogs cannot be negative!"
            ), 400


        # Validate skill scores
        if not (
            1 <= coding_skills <= 10
            and 1 <= dsa_score <= 10
            and 20 <= aptitude_score <= 100
            and 1 <= communication_skills <= 10
            and 0 <= ml_knowledge <= 10
            and 0 <= system_design <= 10
        ):
            return render_template(
                "academic_details.html",
                student=student,
                error="Please enter valid skill scores!"
            ), 400


        # Insert or update student details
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

        # Prepare input data for the ML model
        input_data = pd.DataFrame([{
            "cgpa": cgpa,
            "internships": internship,
            "projects_count": projects,
            "backlogs": backlogs,
            "coding_skills": coding_skills,
            "dsa_score": dsa_score,
            "aptitude_score": aptitude_score,
            "communication_skills": communication_skills,
            "ml_knowledge": ml_knowledge,
            "system_design": system_design
        }])

        # Generate placement prediction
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
            cgpa,
            prediction
        ))

        db.commit()
        history_cursor.close()

        # Redirect after successful submission
        return redirect(url_for("dashboard"))

    # Display the form when the page is opened
    return render_template(
        "academic_details.html",
        student=student
    )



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

        # Generate secure password hash
        hashed_password = generate_password_hash(password)

        # Insert user into database
        cursor = db.cursor()

        query = """
        INSERT INTO users (name, email, password)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, email, hashed_password))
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