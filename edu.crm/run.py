from flask import Flask

def create_app():
    app = Flask(__name__, template_folder='app/templates', static_folder='app/static')
    app.secret_key = 'edu-crm-secret-key-2026'

    from app.teachers.route import teachers_bp
    from app.students.route import students_bp
    from app.courses.route import courses_bp
    from app.auth.route import auth_bp
    from app.dashboard.route import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(students_bp)
    app.register_blueprint(teachers_bp)
    app.register_blueprint(courses_bp)

    return app

app = create_app()

if __name__ == '__main__':
    # Run on 127.0.0.1 and allow port override via PORT env var. Default 5001
    # (macOS may have services bound to port 5000 which can return HTTP 403).
    import os
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=True, host='127.0.0.1', port=port)
