from flask import Flask
from extensions import db,migrate
from routes.student_course_routes import student_course_bp

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///relationship.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    #initialize expectations
    db.init_app(app)
    migrate.init_app(app,db)

    #register blueprints
    app.register_blueprint(student_course_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
    