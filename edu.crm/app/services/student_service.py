from app.data.Data import Data 
def get_all_students():
    return Data.students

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