from database import get_connection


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