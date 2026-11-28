import sqlite3

# Підключення до бази даних
db = sqlite3.connect("university.db")
cursor = db.cursor()

#Створення таблиць
cursor.execute(
    '''CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARE KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        major TEXT
    ) '''
)

cursor.execute(
    '''CREATE TABLE IF NOT EXISTS courses(
        course_id INTEGER PRIMARE KEY AUTOINCREMENT,
        course_name TEXT,
        intrsuctor TEXT
    ) '''
)

cursor.execute(
    '''CREATE TABLE IF NOT EXISTS student_courses(
        id INTEGER PRIMARE KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER,
        FOREIGN KEY (student_id) REFERENCES students (id),
        FOREIGN KEY (course_id) REFERENCES courses (course_id)
    ) '''
)