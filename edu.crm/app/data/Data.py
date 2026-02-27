class Data:
    students = [
        {"id": 1, "name": "Cherif Sidibe", "email": "cherif@edu.com"},
        {"id": 2, "name": "Aminata Diallo", "email": "aminata@edu.com"},
        {"id": 3, "name": "Moussa Camara", "email": "moussa@edu.com"},
    ]

    teachers = [
        {"id": 1, "name": "Dr. Konaté", "email": "konate@edu.com", "speciality": "Mathématiques"},
        {"id": 2, "name": "Prof. Traoré", "email": "traore@edu.com", "speciality": "Informatique"},
        {"id": 3, "name": "Dr. Bah", "email": "bah@edu.com", "speciality": "Physique"},
    ]

    courses = [
        {"id": 1, "title": "Algorithmique", "teacher_id": 2, "student_ids": [1, 2]},
        {"id": 2, "title": "Analyse", "teacher_id": 1, "student_ids": [2, 3]},
        {"id": 3, "title": "Réseaux", "teacher_id": 2, "student_ids": [1, 3]},
    ]

    next_student_id = 4
    next_teacher_id = 4
    next_course_id = 4
