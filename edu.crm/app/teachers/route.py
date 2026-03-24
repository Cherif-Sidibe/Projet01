from flask import Blueprint, render_template, request, redirect, url_for
from app.services.teacher_service import list_teachers, add_teacher, delete_teacher

teachers_bp = Blueprint('teachers', __name__, url_prefix='/teachers')

@teachers_bp.route('/')
def index():
    teachers = list_teachers()
    return render_template('teachers/list.html',
                           teachers=teachers,
                           active_page='teachers',
                           page_title='Enseignants')

@teachers_bp.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    email = request.form.get('email')
    speciality = request.form.get('speciality')
    if name and email and speciality:
        add_teacher(name, email, speciality)
    return redirect(url_for('teachers.index'))

@teachers_bp.route('/delete/<int:teacher_id>', methods=['POST'])
def delete(teacher_id):
    delete_teacher(teacher_id)
    return redirect(url_for('teachers.index'))
