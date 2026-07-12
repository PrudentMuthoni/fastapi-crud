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
        return connection.execute('SELECT * FROM teachers WHERE teacher_id = ?', (teacher_id,)).fetchone()
    

def put_teacher(teacher_id,teacher_data):
    with get_connection() as connection:
        connection.execute('''UPDATE teachers  SET name = ?, school = ?, email = ?, language = ?, teacher_id = ? 
                           WHERE teacher_id = ?''', 
                           (teacher_data.name, 
                            teacher_data.school, 
                            teacher_data.email, 
                            teacher_data.language, 
                            teacher_data.teacher_id, 
                            teacher_id
                            )
                           )
    


def delete_teacher(teacher_id):
    with get_connection() as connection:
         connection.execute('DELETE FROM teachers WHERE teacher_id= ?', (teacher_id,))