from database import get_connection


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