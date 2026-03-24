from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from functools import wraps
from app.data.Data import Data
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# USERS = {
#     'admin': '1234',
#     'prof': 'abcd'
# }

USERS = {user['login']: user['mdp'] for user in Data.users}

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            flash("Vous devez être connecté pour accéder à cette page.", "danger")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'user' in session:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username in USERS and USERS[username] == password:
            session['user'] = username
            flash(f"Bienvenue {username} ! Connexion réussie.", "success")
            return redirect(url_for('dashboard.index'))
        else:
            flash("Nom d'utilisateur ou mot de passe incorrect.", "danger")
            return redirect(url_for('auth.login'))

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    user = session.get('user', '')
    session.clear()
    flash(f"Au revoir {user} ! Vous avez été déconnecté.", "info")
    return redirect(url_for('auth.login'))

@auth_bp.route('/')
def home():
    return redirect(url_for('dashboard.index'))
