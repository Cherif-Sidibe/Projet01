from flask import Flask

def create_app():
    app = Flask(__name__, template_folder='app/templates')
    app.secret_key = 'edu_crm_secret_key'

    from app.teachers.route import teachers_bp
    from app.students.route import students_bp
    from app.courses.route import courses_bp
    from app.auth.route import auth_bp
    app.register_blueprint(teachers_bp)
    app.register_blueprint(students_bp)
    app.register_blueprint(courses_bp)
    app.register_blueprint(auth_bp)
    
    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)