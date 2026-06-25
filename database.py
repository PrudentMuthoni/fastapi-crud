import sqlite3 
from contextlib import contextmanager


sqlite_file_name ="school.db"

@contextmanager
def get_connection():
    connection=sqlite3.connect(sqlite_file_name)
    connection.row_factory =sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def create_table():
    with get_connection() as connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS students(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                          age INTERGER NOT NULL,
                           email TEXT NOT NULL,
                           country TEXT NOT NULL,
                           id_number INTERGER NOT NULL )'''
                           )
        
    
        connection.execute('''CREATE TABLE IF NOT EXISTS teachers(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           school TEXT NOT NULL,
                           email TEXT NOT NULL,
                           language TEXT NOT NULL,
                           teacher_id INTERGER NOT NULL )'''
                           )
        
    
        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           course_id INTERGER NOT NULL,
                           duration INTERGER NOT NULL,
                           department TEXT NOT NULL,
                           no_of_instructors INTERGER NOT NULL )'''
                           )
        
def add_student(name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute('INSERT INTO students(name, age, email, country, id_number) VALUES (?, ?, ?, ?, ?)',
                           (name, age, email, country, id_number),
                           )
        

def get_students():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM students').fetchall()
    
def get_student(student_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    

def put_student(student_id, name, age, email, country, id_number):
    with get_connection() as connection:
       connection.execute('''UPDATE students 
                           SET name = ?, age = ?, email = ?, country = ?, id_number = ? 
                           WHERE id = ?''', 
                           (name, age, email, country, id_number, student_id))
    
    


def delete_student(student_id):
    with get_connection() as connection:
         connection.execute('DELETE FROM students WHERE id = ?', (student_id,))



    
        
def add_teacher(name, school, email, language, teacher_id):
    with get_connection() as connection:
        connection.execute('INSERT INTO teachers(name, school, email, language, teacher_id) VALUES (?, ?, ?, ?, ?)',
                           (name, school, email, language, teacher_id),
                           )
        

def get_teachers():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers').fetchall()
    
def get_teacher(teacher_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers WHERE id = ?', (teacher_id,)).fetchone()
    

def put_teacher(teacher_id,name, school, email, language, teacher_id_num):
    with get_connection() as connection:
        return connection.execute('''UPDATE teachers  SET name = ?, school = ?, email = ?, language = ?, teacher_id = ? 
                           WHERE id = ?''', 
                           (name, school, email, language, teacher_id_num, teacher_id))
    


def delete_teacher(teacher_id):
    with get_connection() as connection:
        return connection.execute('DELETE FROM teachers WHERE id = ?', (teacher_id,))
    



    
        
def add_course(name, course_id, duration, department, no_of_instructors):
    with get_connection() as connection:
        connection.execute('INSERT INTO courses(name, course_id, duration, department, no_of_instructors) VALUES (?, ?, ?, ?, ?)',
                           (name, course_id, duration, department, no_of_instructors),
                           )
        

def get_courses():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses').fetchall()
    
def get_course(course_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses',(course_id,)).fetchone()
    

def put_course(course_id, name, course_id_num, duration, department, no_of_instructors):
    with get_connection() as connection:
        connection.execute('''UPDATE courses 
                           SET name = ?, course_id = ?, duration = ?, department = ?, no_of_instructors = ? 
                           WHERE id = ?''', 
                           (name, course_id_num, duration, department, no_of_instructors, course_id))


def delete_course(course_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id = ?', (course_id,))