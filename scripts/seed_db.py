import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask
from models import init_db, User, Course
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
init_db(app)

with app.app_context():
    # Create Admin
    if not User.find_by_id("admin"):
        User.create_user("admin", "Admin@SDMS#2026", "admin", "System Administrator")
        print("Admin user created: admin / Admin@SDMS#2026")
    else:
        print("Admin user already exists.")

    # Create a test Instructor
    if not User.find_by_id("I501"):
        User.create_user("I501", "Instr@SDMS#2026", "instructor", "Dr. Smith")
        print("Instructor user created: I501 / Instr@SDMS#2026")

    # Create a test Student
    if not User.find_by_id("S101"):
        User.create_user("S101", "Stud@SDMS#2026", "student", "John Doe")
        print("Student user created: S101 / Stud@SDMS#2026")

    # Create initial courses with assigned instructors
    courses = [
        {"id": "CS23321", "name": "Computer Science", "credits": 4, "instructor_id": "I501"},
        {"id": "CS23123", "name": "Data Structures", "credits": 3, "instructor_id": "I503"},
        {"id": "CS23312", "name": "Web Development", "credits": 3, "instructor_id": "I502"}
    ]
    
    from models import mongo
    for c in courses:
        if not mongo.db.courses.find_one({"course_id": c['id']}):
            mongo.db.courses.insert_one({
                "course_id": c['id'],
                "course_name": c['name'],
                "credits": c['credits'],
                "instructor_id": c['instructor_id']
            })
            print(f"Course created: {c['name']}")

    # Add Academic Details for student S101
    academic_data = [
        {"course_id": "CS23321", "grade": "A", "attendance": 95},
        {"course_id": "CS23123", "grade": "B+", "attendance": 88},
        {"course_id": "CS23312", "grade": "A+", "attendance": 100}
    ]

    for data in academic_data:
        # Update grades
        mongo.db.grades.update_one(
            {"student_id": "S101", "course_id": data['course_id']},
            {"$set": {"grade": data['grade']}},
            upsert=True
        )
        # Update attendance
        mongo.db.attendance.update_one(
            {"student_id": "S101", "course_id": data['course_id']},
            {"$set": {"percentage": data['attendance']}},
            upsert=True
        )
    print("Populated academic records for S101.")
