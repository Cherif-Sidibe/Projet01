from app.data.Data import Data 
def list_students(page=None, per_page=None):
    if page is None or per_page is None:
        return Data.students

    total = len(Data.students)
    # clamp page
    if page < 1:
        page = 1
    start = (page - 1) * per_page
    end = start + per_page
    items = Data.students[start:end]
    return items, total


def list_students_paginated(page=1, per_page=5):
    """Return (items, total) always. Non-destructive helper used by routes that
    must enforce pagination while leaving the original `list_students` API
    intact for callers that expect the full list.
    """
    try:
        page = int(page)
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(per_page)
    except (TypeError, ValueError):
        per_page = 5

    total = len(Data.students)
    if per_page < 1:
        per_page = 1
    if page < 1:
        page = 1
    start = (page - 1) * per_page
    end = start + per_page
    items = Data.students[start:end]
    return items, total

def add_student(name , email):
    new_student = { "id" :Data.next_student_id , "name" : name , "email" : email }
    Data.students.append(new_student)
    Data.next_student_id += 1
    return new_student

def get_student_by_id(id) : 
    for s in Data.students : 
        if s["id"] == id : 
            return s
    return None

def delete_student (id ) : 
    for s in Data.students : 
        if s["id"] == id : 
            Data.students.remove(s)
            return True
    return False

