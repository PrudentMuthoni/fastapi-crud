from database import get_connection

def create_table():
    with get_connection() as connection:

        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           course_id INTERGER NOT NULL,
                           duration INTERGER NOT NULL,
                           department TEXT NOT NULL,
                           no_of_instructors INTERGER NOT NULL )'''
                           )