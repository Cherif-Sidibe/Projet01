from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.student_service import get_all_students, add_student, delete_student

students_bp = Blueprint('students', __name__, url_prefix='/students')

@students_bp.route('/')
def index():
    return render_template('students/list.html', students=get_all_students())

@students_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        if name and email:
            add_student(name, email)
            flash("Étudiant ajouté avec succès !")
            return redirect(url_for('students.index'))
    return render_template('students/add.html')

@students_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    if delete_student(id):
        flash("Étudiant supprimé avec succès !")
    else:
        flash("Erreur lors de la suppression.")
    return redirect(url_for('students.index'))