import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "data" / "jobs.db"


def get_connection():
    DB_FILE.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_FILE)


def create_tables():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT,
                location TEXT,
                url TEXT UNIQUE NOT NULL,
                salary TEXT,
                work_mode TEXT,
                description TEXT,
                match_score INTEGER DEFAULT 0,
                apply_priority TEXT DEFAULT 'Low',
                status TEXT DEFAULT 'To Review',
                date_found TEXT
            )
        """)
        conn.commit()


def insert_job(job):
    with get_connection() as conn:
        conn.execute("""
            INSERT OR IGNORE INTO jobs (
                title, company, location, url, salary, work_mode,
                description, match_score, apply_priority, status, date_found
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            job.title,
            job.company,
            job.location,
            job.url,
            job.salary,
            job.work_mode,
            job.description,
            job.match_score,
            job.apply_priority,
            "To Review",
            job.date_found
        ))
        conn.commit()