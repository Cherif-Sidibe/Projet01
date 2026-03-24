from flask import Blueprint, render_template, session
from app.auth.route import login_required
from app.services.student_service import list_students
from app.services.teacher_service import list_teachers
from app.services.course_service import list_courses

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@dashboard_bp.route('/')
@login_required
def index():
    students = list_students()
    teachers = list_teachers()
    courses = list_courses()
    return render_template('dashboard/index.html',
                           active_page='dashboard',
                           page_title='Tableau de bord',
                           students=students,
                           teachers=teachers,
                           courses=courses)
