class TeacherService:
    def __init__(self, data):
        self.data = data
    def add_teacher(self, teacher):
        self.data.teachers.append(teacher)

    def list_teachers(self):
        return self.data.teachers

    def delete_teacher(self, teacher_id):
        for teacher in self.data.teachers:
            if teacher['id'] == teacher_id:
                self.data.teachers.remove(teacher)
                return True
        return False
