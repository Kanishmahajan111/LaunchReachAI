import sqlite3
import csv
import os


def get_connection():
    conn = sqlite3.connect("launchreach.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_tracking (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            founder_name TEXT,
            company_name TEXT,
            email_subject TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_activity(activity, description):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO activities (activity, description)
        VALUES (?, ?)
    """, (activity, description))

    conn.commit()
    conn.close()


def get_recent_activities():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM activities
        ORDER BY id DESC
        LIMIT 5
    """)

    activities = cursor.fetchall()
    conn.close()

    return activities


def add_email_tracking(founder_name, company_name, email_subject, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO email_tracking (
            founder_name, company_name, email_subject, status
        )
        VALUES (?, ?, ?, ?)
    """, (founder_name, company_name, email_subject, status))

    conn.commit()
    conn.close()


def get_email_tracking():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM email_tracking
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    return records


def import_startups():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS startups")

    cursor.execute("""
        CREATE TABLE startups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            industry TEXT,
            website TEXT,
            founder_name TEXT,
            founder_role TEXT,
            location TEXT,
            founder_email TEXT,
            email_status TEXT,
            source TEXT,
            required_skills TEXT
        )
    """)

    file_path = os.path.join("data", "startups.csv")

    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cursor.execute("""
                INSERT INTO startups (
                    company_name, industry, website,
                    founder_name, founder_role, location,
                    founder_email, email_status, source,
                    required_skills
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["company_name"],
                row["industry"],
                row["website"],
                row["founder_name"],
                row["founder_role"],
                row["location"],
                row["founder_email"],
                row["email_status"],
                row["source"],
                row["required_skills"]
            ))

    conn.commit()
    conn.close()