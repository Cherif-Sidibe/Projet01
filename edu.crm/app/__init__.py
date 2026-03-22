from flask import Flask, redirect, url_for
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Blueprint auth - Étudiant 1
    from app.auth.route import auth_bp
    app.register_blueprint(auth_bp)
    
    # Redirection de / vers /auth/login
    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))

    return app