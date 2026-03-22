from app.data.Data import Data

def list_teachers():
    return Data.teachers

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
