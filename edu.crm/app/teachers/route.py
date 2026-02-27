from flask import Blueprint
teachers_bp = Blueprint('teachers', __name__, url_prefix='/teachers')

@teachers_bp.route('/')
def index():
    return "Teachers Index Page"

@teachers_bp.route('/list')
def lis():
    return "List of Teachers"

@teachers_bp.route('/add')
def add():
    return f"Add Teacher "

@teachers_bp.route('/delete/<int:teacher_id>')
def delete(teacher_id):
    return f"Delete Teacher {teacher_id}"