import sqlite3
from datetime import datetime


DB_NAME = "job_tracker.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            job_title TEXT,
            match_score REAL,
            status TEXT,
            date_added TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_application(company_name, job_title, match_score, status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications (
            company_name,
            job_title,
            match_score,
            status,
            date_added
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        company_name,
        job_title,
        match_score,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M")
    ))

    conn.commit()
    conn.close()


def get_applications():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT company_name, job_title, match_score, status, date_added
        FROM applications
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows