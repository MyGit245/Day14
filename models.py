from extensions import db

class Student(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    name = db.Column(db.String(50),nullable= False)
    email = db.Column(db.String(100),unique = True,nullable = True)#new colum added
    courses = db.relationship("Course",backref="student",lazy=True)

    def __repr__(self):
        return f"<Student {self.name}>"
    
class Course(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    title = db.Column(db.String(50),unique = True,nullable = False)
    student_id = db.Column(db.Integer,db.ForeignKey("student.id"),nullable = False)

    def __repr__(self):
        return f"<Course : {self.title}>"