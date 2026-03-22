from flask import  Blueprint,render_template, request, redirect, url_for, flash
from app.services import course_service, teacher_service, student_service

courses_bp = Blueprint('courses', __name__, url_prefix='/courses')


@courses_bp.route('/')
def list_courses():
    """Affiche la liste de tous les cours"""
    courses = course_service.list_courses()
    teachers = teacher_service.list_teachers()
    
    # Créer un dictionnaire pour accéder facilement aux enseignants
    teachers_dict = {t['id']: t for t in teachers}
    
    return render_template('courses/list.html', 
                         courses=courses, 
                         teachers_dict=teachers_dict)

@courses_bp.route('/create', methods=['GET', 'POST'])
def create_course():
    """Crée un nouveau cours"""
    if request.method == 'POST':
        title = request.form.get('title')
        teacher_id = int(request.form.get('teacher_id'))
        
        # Vérifier que l'enseignant existe
        teacher = teacher_service.get_teacher_by_id(teacher_id)
        
        if not teacher:
            flash('Enseignant introuvable', 'danger')
            return redirect(url_for('courses.create_course'))
        
        course_service.add_course(title, teacher_id)
        flash(f'Cours "{title}" créé avec succès', 'success')
        return redirect(url_for('courses.list_courses'))
    
    # GET : afficher le formulaire
    teachers = teacher_service.list_teachers()
    return render_template('courses/create.html', teachers=teachers)

@courses_bp.route('/delete/<int:course_id>')
def delete_course(course_id):
    """Supprime un cours"""
    course = course_service.get_course_by_id(course_id)
    
    if not course:
        flash('Cours introuvable', 'danger')
    else:
        course_service.delete_course(course_id)
        flash(f'Cours "{course["title"]}" supprimé', 'info')
    
    return redirect(url_for('courses.list_courses'))

@courses_bp.route('/<int:course_id>/assign-student', methods=['GET', 'POST'])
def assign_student(course_id):
    """Assigne un étudiant à un cours"""
    course = course_service.get_course_by_id(course_id)
    
    if not course:
        flash('Cours introuvable', 'danger')
        return redirect(url_for('courses.list_courses'))
    
    if request.method == 'POST':
        student_id = int(request.form.get('student_id'))
        
        # Vérifier que l'étudiant existe
        student = student_service.get_student_by_id(student_id)
        
        if not student:
            flash('Étudiant introuvable', 'danger')
        elif course_service.assign_student_to_course(course_id, student_id):
            flash(f'Étudiant {student["name"]} assigné au cours', 'success')
        else:
            flash('Étudiant déjà inscrit à ce cours', 'warning')
        
        return redirect(url_for('courses.assign_student', course_id=course_id))
    
    # GET : afficher le formulaire
    students = student_service.list_students()
    return render_template('courses/assign_student.html', 
                         course=course, 
                         students=students)