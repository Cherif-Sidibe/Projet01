from app.data.Data import Data

def list_teachers():
    return Data.teachers


def list_teachers_paginated(page=1, per_page=5, search=''):
    try:
        page = int(page)
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(per_page)
    except (TypeError, ValueError):
        per_page = 5

    if search:
        filtered = [t for t in Data.teachers if search.lower() in t['name'].lower()]
    else:
        filtered = Data.teachers

    total = len(filtered)
    if per_page < 1:
        per_page = 1
    if page < 1:
        page = 1
    start = (page - 1) * per_page
    end = start + per_page
    items = filtered[start:end]
    return items, total

def add_teacher( name, email, speciality):
    new_teacher = {
        "id": Data.next_teacher_id,
        "name": name,
        "email": email,
        "speciality": speciality
    }
    Data.teachers.append(new_teacher)
    Data.next_teacher_id += 1
    return new_teacher


def delete_teacher(teacher_id):
    for teacher in Data.teachers:
        if teacher['id'] == teacher_id:
            Data.teachers.remove(teacher)
            return True
    return False
    
def get_teacher_by_id( teacher_id):
    for teacher in Data.teachers:
        if teacher['id'] == teacher_id:
            return teacher
    return None
