from flask import Flask, render_template, request, session
import sqlite3
import os
import fitz
from werkzeug.utils import secure_filename
from database import (
    create_tables,
    get_recent_activities,
    add_activity,
    import_startups,
    get_email_tracking,
    add_email_tracking
)
app = Flask(__name__)
app.secret_key = "launchreach_secret_key_2026"
create_tables()
import_startups()

def get_dashboard_stats():
    conn = sqlite3.connect("launchreach.db")
    cursor = conn.cursor()

    # Tables exist nahi karti toh create hongi
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS startups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS founders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            founder_name TEXT
        )
    """)

    

    cursor.execute("SELECT COUNT(*) FROM startups")
    total_startups = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM founders")
    total_founders = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM emails")
    total_emails = cursor.fetchone()[0]

    conn.commit()
    conn.close()

    return {
        "startups": total_startups,
        "founders": total_founders,
        "emails": total_emails
    }


@app.route("/")
def dashboard():
    stats = get_dashboard_stats()
    activities = get_recent_activities()

    return render_template(
        "index.html",
        stats=stats,
        activities=activities
    )
@app.route("/profile")
def profile():
    return render_template("profile.html")
@app.route("/startups")
def discover_startups():
    conn = sqlite3.connect("launchreach.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM startups")
    startups = cursor.fetchall()

    cursor.execute("SELECT DISTINCT industry FROM startups")
    industries = [row["industry"] for row in cursor.fetchall() if row["industry"]]

    conn.close()

    return render_template(
        "startups.html",
        startups=startups,
        industries=industries
    )
@app.route("/founder")
def founder_profiles():
    conn = sqlite3.connect("launchreach.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM startups")
    founders = cursor.fetchall()

    conn.close()

    return render_template(
        "founder.html",
        founders=founders
    )
@app.route("/emails")
def email_studio():

    conn = sqlite3.connect("launchreach.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM startups")

    founders = cursor.fetchall()

    conn.close()

    return render_template(
        "emails.html",
        founders=founders
    )
@app.route("/upload-resume", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return "No resume uploaded!"

    file = request.files["resume"]

    if file.filename == "":
        return "Please select a resume!"

    if not file.filename.lower().endswith(".pdf"):
        return "Only PDF files are allowed!"

    os.makedirs("uploads", exist_ok=True)

    filename = secure_filename(file.filename)
    filepath = os.path.join("uploads", filename)

    file.save(filepath)

    pdf = fitz.open(filepath)

    resume_text = ""

    for page in pdf:
        resume_text += page.get_text()

    pdf.close()

    skills_list = [
        "Python", "Java", "C++", "SQL",
        "Machine Learning", "Deep Learning",
        "Flask", "Django", "HTML", "CSS",
        "JavaScript", "React", "AI", "RAG",
        "LLM", "Generative AI"
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    session["resume_skills"] = found_skills

    return render_template(
    "profile_results.html",
    name=request.form.get("name"),
    email=request.form.get("email"),
    skills=found_skills,
    resume_text=resume_text
)
@app.route("/matches")
def startup_matches():

    user_skills = session.get("resume_skills", [])

    if not user_skills:
        return "Please upload your resume first!"

    conn = sqlite3.connect("launchreach.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM startups")
    startups = cursor.fetchall()

    print("USER SKILLS:", user_skills)

    for startup in startups:
        print("COMPANY:", startup["company_name"])
        print("REQUIRED SKILLS:", startup["required_skills"])

    conn.close()

    matches = []

    for startup in startups:

        required = startup["required_skills"] or ""
        print("RAW REQUIRED:", repr(required))
        print("USER SKILLS:", repr(user_skills))

        required_skills = [
            skill.strip().lower()
            for skill in required.split(",")
            if skill.strip()
        ]

        user_skill_names = [
            skill.lower() for skill in user_skills
        ]

        matched_skills = [
            skill for skill in required_skills
            if any(
                user_skill in skill or skill in user_skill
                for user_skill in user_skill_names
            )
        ]

        score = round(
            len(matched_skills) / len(required_skills) * 100
        ) if required_skills else 0

        startup_data = dict(startup)
        startup_data["match_score"] = score
        startup_data["matched_skills"] = matched_skills

        matches.append(startup_data)

    matches.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return render_template(
        "matches.html",
        matches=matches
    )

    return render_template(
        "matches.html",
        matches=matches
    )

@app.route("/test-activity")
def test_activity(): 
    add_activity(
        "Resume Uploaded",
        "Your professional profile activity was recorded."
    )
    return "Activity added successfully!"
@app.route("/tracking")
def tracking():

    records = get_email_tracking()

    return render_template(
        "tracking.html",
        records=records
    )
@app.route("/track-email", methods=["POST"])
def track_email():

    data = request.get_json()

    add_email_tracking(
        data.get("founder_name"),
        data.get("company_name"),
        data.get("email_subject"),
        data.get("status", "Generated")
    )

    return {"success": True}
if __name__ == "__main__":
    app.run(debug=True)
