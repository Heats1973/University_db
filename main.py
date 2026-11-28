import sqlite3

# Підключення до бази даних
db = sqlite3.connect("university.db")
cursor = db.cursor()

#Створення таблиць
cursor.execute(
    '''CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        major TEXT
    ) '''
)

cursor.execute(
    '''CREATE TABLE IF NOT EXISTS courses(
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_name TEXT,
        intrsuctor TEXT
    ) '''
)

cursor.execute(
    '''CREATE TABLE IF NOT EXISTS student_courses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER,
        FOREIGN KEY (student_id) REFERENCES students (id),
        FOREIGN KEY (course_id) REFERENCES courses (course_id)
    ) '''
)

def add_student(name_db:str, age_db:int, major_db:str):
    cursor.execute(
    '''INSERT INTO students(name, age, major)
    VALUES (?,?,?)
    ''', (name_db, age_db, major_db)
    )
    db.commit()
    db.close()

def add_course(coursename_db:str, instructor_db:str):
    cursor.execute(
    '''INSERT INTO courses(course_name, intrsuctor)
    VALUES (?,?)
    ''', (coursename_db, instructor_db)
    )
    db.commit()
    db.close()

def bind_student_to_course(student_id_db:int, course_id_db:int):
    cursor.execute(
    '''INSERT INTO student_courses (student_id, course_id)
    VALUES (?,?)
    ''', (student_id_db, course_id_db)
    )
    db.commit()
    db.close()

def show_students():
    cursor.execute(
    '''SELECT * FROM students'''
    )
    return cursor.fetchall()

def show_courses():
    cursor.execute(
    '''SELECT * FROM courses'''
    )
    return cursor.fetchall()

def show_students_of_course(course_id_db: int):
    cursor.execute('''
        SELECT students.*
        FROM students
        JOIN student_courses
        ON students.id = student_courses.student_id
        WHERE student_courses.course_id = ?
    ''', (course_id_db,))

    return cursor.fetchall()

while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input ("Оберіть опцію (1-7): ")

    if choice == "1":
        student_name = input("Введіть ім'я студента")
        age = int(input("Введіть вік студента"))
        major = input("Введіть спеціальність студента")
        add_student(name_db=student_name, age_db=age, major_db=major)

    elif choice == "2":
        course_name = input("Введіть ім'я курсу")
        instructor = input("Введіть ім'я інструктора курсу")
        add_course(coursename_db=course_name, instructor_db=instructor)

    elif choice == "3":
        print(show_students())

    elif choice == "4":
        print(show_courses())

    elif choice == "5":
        student_id = int(input("Введіть id студента "))
        course_id = int(input("Введіть id курса"))
        bind_student_to_course(student_id_db=student_id, course_id_db=course_id)

    elif choice == "6":
        course_id = int(input("Введи айді курсу"))
        print(show_students_of_course(course_id_db=course_id))

    elif choice == "7":
        break

    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")