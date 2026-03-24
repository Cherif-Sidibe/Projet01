class Data:
    users = [
        {"id": 1, "name": "Admin", "login": "admin", "mdp": "1234"},
        {"id": 2, "name": "Cherif Sidibe", "login": "cherif", "mdp": "1234"},
        {"id": 3, "name": "Aminata Diallo", "login": "aminata", "mdp": "1234"},
            ]

    students = [
        {"id": 1, "name": "Cherif Sidibe", "email": "cherif@edu.com","mdp": "1234"},
        {"id": 2, "name": "Amadou Diallo", "email": "amadou@edu.com","mdp": "1234"},
        {"id": 3, "name": "Moussa Camara", "email": "moussa@edu.com","mdp": "1234"},
        {"id": 4, "name": "Nour", "email": "nour@edu.com","mdp": "1234"},
        {"id": 5, "name": "Youssouf Keita", "email": "youssouf@edu.com","mdp": "1234"}

    ]

    teachers = [
        {"id": 1, "name": "Dr. Konaté", "email": "konate@edu.com","mdp": "1234" ,"speciality": "Mathématiques"},
        {"id": 2, "name": "Prof. Traoré", "email": "traore@edu.com","mdp": "1234" ,"speciality": "Informatique"},
        {"id": 3, "name": "Dr. Bah", "email": "bah@edu.com","mdp": "1234" ,"speciality": "Physique"},
        {"id": 4, "name": "Mme. Sow", "email": "sow@edu.com","mdp": "1234" ,"speciality": "Chimie"},
        {"id": 5, "name": "M. Diakité", "email": "diakite@edu.com","mdp": "1234" ,"speciality": "Mathématiques"},
        {"id": 6, "name": "M. diallo", "email": "diakite@edu.com","mdp": "1234" ,"speciality": "Mathématiques"}
        

    ]

    courses = [
        {"id": 1, "title": "Algorithmique", "teacher_id": 2, "student_ids": [1, 2]},
        {"id": 2, "title": "Analyse", "teacher_id": 1, "student_ids": [2, 3]},
        {"id": 3, "title": "Réseaux", "teacher_id": 2, "student_ids": [1, 3]},
    ]

    next_student_id = 4
    next_teacher_id = 4
    next_course_id = 4
