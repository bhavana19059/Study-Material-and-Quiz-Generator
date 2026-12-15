
import sqlite3
from datetime import datetime

DATABASE_NAME = "studygen.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_name TEXT NOT NULL,
            upload_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_name TEXT NOT NULL,
            total_questions INTEGER,
            score INTEGER,
            attempt_date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_document(document_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO documents (document_name, upload_date) VALUES (?, ?)",
        (document_name, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )

    conn.commit()
    conn.close()


def save_quiz_result(document_name, total_questions, score):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO quiz_history
        (document_name, total_questions, score, attempt_date)
        VALUES (?, ?, ?, ?)""",
        (
            document_name,
            total_questions,
            score,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    conn.commit()
    conn.close()


def get_documents():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM documents ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records


def get_quiz_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM quiz_history ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records
