from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.auth.route import login_required
from app.services import course_service, teacher_service, student_service
from app.services.course_service import list_courses_paginated

courses_bp = Blueprint('courses', __name__, url_prefix='/courses')

@courses_bp.route('/')
@login_required
def list_courses():
    try:
        page = int(request.args.get('page', 1))
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(request.args.get('per_page', 5))
    except (TypeError, ValueError):
        per_page = 5

    search = request.args.get('q', '').strip()

    courses, total = list_courses_paginated(page=page, per_page=per_page, search=search)
    pages = 1
    if per_page > 0:
        pages = (total + per_page - 1) // per_page

    teachers = teacher_service.list_teachers()
    students = student_service.list_students()
    teachers_dict = {t['id']: t for t in teachers}
    students_dict = {s['id']: s for s in students}
    return render_template('courses/list.html',
                           courses=courses,
                           total=total,
                           page=page,
                           per_page=per_page,
                           pages=pages,
                           search=search,
                           teachers=teachers,
                           teachers_dict=teachers_dict,
                           students_dict=students_dict,
                           active_page='courses',
                           page_title='Cours')

@courses_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_course():
    if request.method == 'POST':
        title = request.form.get('title')
        teacher_id = int(request.form.get('teacher_id'))
        teacher = teacher_service.get_teacher_by_id(teacher_id)
        if not teacher:
            flash('Enseignant introuvable', 'danger')
            return redirect(url_for('courses.list_courses'))
        course_service.add_course(title, teacher_id)
        flash(f'Cours "{title}" créé avec succès', 'success')
        return redirect(url_for('courses.list_courses'))
    return redirect(url_for('courses.list_courses'))

@courses_bp.route('/delete/<int:course_id>', methods=['POST'])
@login_required
def delete_course(course_id):
    course = course_service.get_course_by_id(course_id)
    if not course:
        flash('Cours introuvable', 'danger')
    else:
        course_service.delete_course(course_id)
        flash(f'Cours "{course["title"]}" supprimé', 'info')
    return redirect(url_for('courses.list_courses'))

@courses_bp.route('/<int:course_id>/assign-student', methods=['GET', 'POST'])
@login_required
def assign_student(course_id):
    course = course_service.get_course_by_id(course_id)
    if not course:
        flash('Cours introuvable', 'danger')
        return redirect(url_for('courses.list_courses'))
    if request.method == 'POST':
        student_id = int(request.form.get('student_id'))
        student = student_service.get_student_by_id(student_id)
        if not student:
            flash('Étudiant introuvable', 'danger')
        elif course_service.assign_student_to_course(course_id, student_id):
            flash(f'{student["name"]} inscrit au cours avec succès.', 'success')
        else:
            flash('Cet étudiant est déjà inscrit à ce cours.', 'warning')
        return redirect(url_for('courses.assign_student', course_id=course_id))
    search = request.args.get('q', '').strip()
    all_students = student_service.list_students()
    enrolled_ids = course.get('student_ids', [])
    enrolled = [s for s in all_students if s['id'] in enrolled_ids]
    if search:
        enrolled = [s for s in enrolled if search.lower() in s['name'].lower()]
    available = [s for s in all_students if s['id'] not in enrolled_ids]
    return render_template('courses/assign_student.html',
                           course=course,
                           enrolled=enrolled,
                           available=available,
                           search=search,
                           active_page='courses',
                           page_title='Gestion du cours')

@courses_bp.route('/<int:course_id>/remove-student/<int:student_id>', methods=['POST'])
@login_required
def remove_student(course_id, student_id):
    student = student_service.get_student_by_id(student_id)
    if course_service.remove_student_from_course(course_id, student_id):
        name = student['name'] if student else student_id
        flash(f'{name} désinscrit du cours.', 'info')
    return redirect(url_for('courses.assign_student', course_id=course_id))
