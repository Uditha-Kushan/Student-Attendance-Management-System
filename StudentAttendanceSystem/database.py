
import sqlite3

def connect_db():
    return sqlite3.connect("attendance.db")


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            student_id TEXT UNIQUE NOT NULL,
            course TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_student(name, student_id, course):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO students (name, student_id, course) VALUES (?, ?, ?)",
        (name, student_id, course)
    )

    connection.commit()
    connection.close()


def get_students():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()
    return students


def update_student(student_id, name, course):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE students SET name=?, course=? WHERE student_id=?",
        (name, course, student_id)
    )

    connection.commit()
    connection.close()


def delete_student(student_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE student_id=?",
        (student_id,)
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("Database is ready!")

    
def create_attendance_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL,
            UNIQUE(student_id, date)
        )
    """)

    connection.commit()
    connection.close()


def mark_attendance(student_id, date, status):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO attendance
        (student_id, date, status)
        VALUES (?, ?, ?)
    """, (student_id, date, status))

    connection.commit()
    connection.close()

def get_attendance(date):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT students.student_id, students.name,
               students.course, attendance.status
        FROM attendance
        JOIN students
        ON students.student_id = attendance.student_id
        WHERE attendance.date = ?
    """, (date,))

    records = cursor.fetchall()
    connection.close()

    return records


def get_attendance_summary():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            students.student_id,
            students.name,
            students.course,
            SUM(CASE WHEN attendance.status = 'Present'
                THEN 1 ELSE 0 END),
            SUM(CASE WHEN attendance.status = 'Absent'
                THEN 1 ELSE 0 END),
            COUNT(attendance.id)
        FROM students
        LEFT JOIN attendance
        ON students.student_id = attendance.student_id
        GROUP BY students.student_id
    """)

    records = cursor.fetchall()
    connection.close()

    return records

 
from datetime import date



def get_attendance_summary_by_date(selected_date):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            students.student_id,
            students.name,
            students.course,
            SUM(CASE WHEN attendance.status = 'Present'
                THEN 1 ELSE 0 END),
            SUM(CASE WHEN attendance.status = 'Absent'
                THEN 1 ELSE 0 END),
            COUNT(attendance.id)
        FROM students
        LEFT JOIN attendance
        ON students.student_id = attendance.student_id
        AND attendance.date = ?
        GROUP BY students.student_id
    """, (selected_date,))

    records = cursor.fetchall()
    connection.close()

    return records

def get_dashboard_stats():
    connection = connect_db()
    cursor = connection.cursor()

    today = date.today().strftime("%Y-%m-%d")

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("""
        SELECT
            SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'Absent' THEN 1 ELSE 0 END)
        FROM attendance
        WHERE date = ?
    """, (today,))

    result = cursor.fetchone()

    present = result[0] or 0
    absent = result[1] or 0

    total_marked = present + absent

    percentage = (
        (present / total_marked) * 100
        if total_marked > 0 else 0
    )

    connection.close()

    return total_students, present, absent, percentage


import hashlib

def create_users_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def add_user(username, password):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hash_password(password))
        )
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()


def check_user(username, password):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hash_password(password))
    )

    user = cursor.fetchone()
    connection.close()

    return user is not None

def setup_default_admin():
    create_users_table()
    add_user("admin", "1234")

def change_password(username, old_password, new_password):
    connection = connect_db()
    cursor = connection.cursor()

    old_hashed = hash_password(old_password)
    new_hashed = hash_password(new_password)

    cursor.execute("""
        UPDATE users
        SET password = ?
        WHERE username = ? AND password = ?
    """, (new_hashed, username, old_hashed))

    updated = cursor.rowcount

    connection.commit()
    connection.close()

    return updated > 0



def search_students(keyword):
    connection = connect_db()
    cursor = connection.cursor()

    search_text = f"%{keyword}%"

    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ?
        OR student_id LIKE ?
    """, (search_text, search_text))

    results = cursor.fetchall()
    connection.close()

    return results



def filter_students_by_course(course):
    connection = connect_db()
    cursor = connection.cursor()

    if course == "All Courses":
        cursor.execute("SELECT * FROM students")
    else:
        cursor.execute(
            "SELECT * FROM students WHERE course = ?",
            (course,)
        )

    results = cursor.fetchall()
    connection.close()

    return results
