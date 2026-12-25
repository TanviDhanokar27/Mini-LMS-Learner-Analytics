
import sqlite3
import random
from datetime import datetime, timedelta

DB_NAME = "lms_database.db"

random.seed(42)

first_names = [
    "Aarav", "Vivaan", "Aditya", "Arjun", "Rohan",
    "Ishaan", "Kabir", "Rahul", "Ananya", "Diya",
    "Priya", "Sneha", "Aisha", "Meera", "Kavya",
    "Neha", "Pooja", "Riya", "Sana", "Tanvi"
]

last_names = [
    "Sharma", "Patel", "Verma", "Gupta", "Joshi",
    "Shah", "Kulkarni", "Deshmukh", "Mehta", "Rao"
]

departments = [
    "Computer Science",
    "Information Technology",
    "Data Science",
    "Electronics",
    "Business Administration"
]

courses = [
    ("Python Programming", "Dr. Sharma", 8, "Programming"),
    ("Data Analytics", "Prof. Mehta", 10, "Analytics"),
    ("Machine Learning", "Dr. Patel", 12, "AI & ML"),
    ("Database Management", "Prof. Rao", 6, "Database"),
    ("Web Development", "Dr. Joshi", 10, "Development")
]

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Insert courses
for course in courses:
    cursor.execute("""
        INSERT INTO courses
        (course_name, instructor, duration_weeks, category)
        VALUES (?, ?, ?, ?)
    """, course)

# Insert students
for i in range(100):
    first = random.choice(first_names)
    last = random.choice(last_names)

    name = f"{first} {last}"
    email = f"student{i+1}@example.com"
    department = random.choice(departments)

    cursor.execute("""
        INSERT INTO students
        (name, email, department)
        VALUES (?, ?, ?)
    """, (name, email, department))

# Insert enrolments
for student_id in range(1, 101):

    selected_courses = random.sample(
        range(1, 6),
        random.randint(2, 4)
    )

    for course_id in selected_courses:

        progress = random.randint(10, 100)
        quiz_score = random.randint(30, 100)

        days_ago = random.randint(0, 30)
        last_active = (
            datetime.now() - timedelta(days=days_ago)
        ).strftime("%Y-%m-%d")

        cursor.execute("""
            INSERT INTO enrolments
            (student_id, course_id, progress,
             quiz_score, last_active)
            VALUES (?, ?, ?, ?, ?)
        """, (
            student_id,
            course_id,
            progress,
            quiz_score,
            last_active
        ))

# Insert feedback
feedback_comments = [
    "Excellent course and helpful instructor",
    "Course material is difficult to understand",
    "Very useful learning resources",
    "Video lectures need improvement",
    "Great practical examples",
    "Technical issues during classes",
    "Good course structure",
    "Need more assignments and practice"
]

for _ in range(100):
    student_id = random.randint(1, 100)
    course_id = random.randint(1, 5)
    comments = random.choice(feedback_comments)

    cursor.execute("""
        INSERT INTO feedback
        (student_id, course_id, comments)
        VALUES (?, ?, ?)
    """, (student_id, course_id, comments))

conn.commit()
conn.close()

print("Sample data generated successfully!")
print("100 students, 5 courses, enrolments and 100 feedback records added.")
