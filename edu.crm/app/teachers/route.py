from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.auth.route import login_required
from app.services.teacher_service import list_teachers, list_teachers_paginated, add_teacher, delete_teacher

teachers_bp = Blueprint('teachers', __name__, url_prefix='/teachers')

@teachers_bp.route('/')
@login_required
def index():
    try:
        page = int(request.args.get('page', 1))
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(request.args.get('per_page', 5))
    except (TypeError, ValueError):
        per_page = 5
    search = request.args.get('q', '').strip()

    teachers_page, total = list_teachers_paginated(page=page, per_page=per_page, search=search)
    pages = 1
    if per_page > 0:
        pages = (total + per_page - 1) // per_page

    return render_template('teachers/list.html',
                           teachers=teachers_page,
                           total=total,
                           page=page,
                           per_page=per_page,
                           pages=pages,
                           search=search,
                           active_page='teachers',
                           page_title='Enseignants')

@teachers_bp.route('/add', methods=['POST'])
@login_required
def add():
    name = request.form.get('name')
    email = request.form.get('email')
    speciality = request.form.get('speciality')
    if name and email and speciality:
        add_teacher(name, email, speciality)
        flash("Enseignant ajouté avec succès !", "success")
    return redirect(url_for('teachers.index'))

@teachers_bp.route('/delete/<int:teacher_id>', methods=['POST'])
@login_required
def delete(teacher_id):
    delete_teacher(teacher_id)
    flash("Enseignant supprimé.", "info")
    return redirect(url_for('teachers.index'))
