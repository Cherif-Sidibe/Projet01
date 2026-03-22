from flask import Flask

def create_app():
    app = Flask(__name__, template_folder='app/templates')

    from app.teachers.route import teachers_bp
    app.register_blueprint(teachers_bp)

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)