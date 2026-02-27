from abc import ABC, abstractmethod

class ITeacherService(ABC):

    @abstractmethod
    def add_teacher(self, name, email, speciality):
        pass

    @abstractmethod
    def list_teachers(self):
        pass

    @abstractmethod
    def delete_teacher(self, teacher_id):
        pass

    @abstractmethod
    def get_teacher_by_id(self, teacher_id):
        pass