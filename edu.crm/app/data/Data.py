class Data:
    users = [
        {"id": 1, "name": "Admin", "login": "admin", "mdp": "1234"},
        {"id": 2, "name": "Cherif Sidibe", "login": "cherif", "mdp": "1234"},
        {"id": 3, "name": "Aminata Diallo", "login": "aminata", "mdp": "1234"},
            ]

    students = [
        {"id": 1, "name": "Cherif Sidibe", "email": "cherif@edu.com","mdp": "1234"},
        {"id": 2, "name": "Aminata Diallo", "email": "aminata@edu.com","mdp": "1234"},
        {"id": 3, "name": "Moussa Camara", "email": "moussa@edu.com","mdp": "1234"},
    ]

    teachers = [
        {"id": 1, "name": "Dr. Konaté", "email": "konate@edu.com","mdp": "1234" ,"speciality": "Mathématiques"},
        {"id": 2, "name": "Prof. Traoré", "email": "traore@edu.com","mdp": "1234" ,"speciality": "Informatique"},
        {"id": 3, "name": "Dr. Bah", "email": "bah@edu.com","mdp": "1234" ,"speciality": "Physique"},
    ]

    courses = [
        {"id": 1, "title": "Algorithmique", "teacher_id": 2, "student_ids": [1, 2]},
        {"id": 2, "title": "Analyse", "teacher_id": 1, "student_ids": [2, 3]},
        {"id": 3, "title": "Réseaux", "teacher_id": 2, "student_ids": [1, 3]},
    ]

    next_student_id = 4
    next_teacher_id = 4
    next_course_id = 4
