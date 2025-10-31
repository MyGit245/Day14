from flask import Blueprint,request,jsonify
from models import Student,Course
from extensions import db

student_course_bp = Blueprint("student_course",__name__)

@student_course_bp.route("/students",methods = ["POST"])
def add_student():
    data = request.get_json()
    student = Student(name = data["name"])
    db.session.add(student)
    db.session.commit()
    return jsonify({"message": "student created","id": student.id}),201

@student_course_bp.route("/courses",methods = ["POST"])
def add_course():
    data = request.get_json()
    course = Course(title = data["title"],student_id = data["student_id"])
    db.session.add(course)
    db.session.commit()
    return jsonify({"message": "course added","id":course.id}),201

@student_course_bp.route("/students/<int:id>/courses",methods = ["GET"])
def get_courses_by_student(id):
    student = Student.query.get_or_404(id)
    return jsonify({
        "name": student.name,
        "courses": [c.title for c in student.courses]
    })
