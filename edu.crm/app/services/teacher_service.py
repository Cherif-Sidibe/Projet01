class TeacherService:
    def __init__(self, data):
        self.data = data

    def list_teachers(self):
        return self.data.teachers

    def add_teacher(self, name, email, speciality):
        new_teacher = {
            "id": self.data.next_teacher_id,
            "name": name,
            "email": email,
            "speciality": speciality
        }
        self.data.teachers.append(new_teacher)
        self.data.next_teacher_id += 1
        return new_teacher


    def delete_teacher(self, teacher_id):
        for teacher in self.data.teachers:
            if teacher['id'] == teacher_id:
                self.data.teachers.remove(teacher)
                return True
        return False
    
    def get_teacher_by_id(self, teacher_id):
        for teacher in self.data.teachers:
            if teacher['id'] == teacher_id:
                return teacher
        return None
