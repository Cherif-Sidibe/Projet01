from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.auth.route import login_required
from app.services.student_service import list_students, list_students_paginated, add_student, delete_student

students_bp = Blueprint('students', __name__, url_prefix='/students')

@students_bp.route('/')
@login_required
def index():
    try:
        page = int(request.args.get('page', 1))
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(request.args.get('per_page', 3))
    except (TypeError, ValueError):
        per_page = 3
    search = request.args.get('q', '').strip()

    students_page, total = list_students_paginated(page=page, per_page=per_page, search=search)

    pages = 1
    if per_page > 0:
        pages = (total + per_page - 1) // per_page

    return render_template(
        'students/list.html',
        students=students_page,
        total=total,
        page=page,
        per_page=per_page,
        pages=pages,
        search=search,
        active_page='students',
        page_title='Étudiants',
    )

@students_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        if name and email:
            add_student(name, email)
            flash("Étudiant ajouté avec succès !", "success")
            return redirect(url_for('students.index'))
    return redirect(url_for('students.index'))

@students_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    if delete_student(id):
        flash("Étudiant supprimé avec succès !", "info")
    else:
        flash("Erreur lors de la suppression.", "danger")
    return redirect(url_for('students.index'))
