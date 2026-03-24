COURSES = []
COURSE_ID_CPT = 1

def add_course(title, teacher_id):
    global COURSE_ID_CPT

    course = {
        'id': COURSE_ID_CPT,
        'title': title,
        'teacher_id': teacher_id,
        'student_ids': []  
    }

    COURSES.append(course)
    COURSE_ID_CPT += 1
    return course

def list_courses():
    return COURSES


def list_courses_paginated(page=1, per_page=5, search=''):
    try:
        page = int(page)
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(per_page)
    except (TypeError, ValueError):
        per_page = 5

    if search:
        filtered = [c for c in COURSES if search.lower() in c['title'].lower()]
    else:
        filtered = COURSES

    total = len(filtered)
    if per_page < 1:
        per_page = 1
    if page < 1:
        page = 1
    start = (page - 1) * per_page
    end = start + per_page
    items = filtered[start:end]
    return items, total

def get_course_by_id(course_id):
    for course in COURSES:
        if course['id'] == course_id:
            return course
    return None

def delete_course(course_id):
    global COURSES
    COURSES = [
        c for c in COURSES if c['id'] != course_id
    ]

def assign_student_to_course(course_id, student_id):
    course = get_course_by_id(course_id)

    if course and student_id not in course['student_ids']:
        course['student_ids'].append(student_id)
        return True
    return False

def remove_student_from_course(course_id, student_id):
    course = get_course_by_id(course_id)

    if course and student_id in course['student_ids']:
        course['student_ids'].remove(student_id)
        return True
    return False
