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
