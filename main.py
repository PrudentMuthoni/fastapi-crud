from fastapi import FastAPI
from pydantic import BaseModel
from database import (create_table, add_student, get_students,get_student, put_student, delete_student,
                      add_teacher, get_teachers,get_teacher, put_teacher, delete_teacher, 
                      add_course, get_courses,get_course, put_course, delete_course
)

app=FastAPI()
create_table()


@app.get("/")
def home():
    return {"message": "Welcome to my API server"}

@app.get("/students")
def list_student():
    students=get_students([{
        "name":"Muthoni",
        "age": 12,
        "email":"muthoni@gmail",
        "country":"Kenya",
        "id_number":273647
    }])
    return students



class Student(BaseModel):
    name:str
    age:int
    email:str
    country:str
    id_number:int


@app.post("/students")   
def register_student(student:Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)
    get_students()
    return student




@app.get("students/{id}")
def student_detail(id:int):
    student=get_student(id)
    return student


@app.put("students/{id}")
def student_detail(id:int):
    student=put_student(id)
    return student


@app.delete("students/{id}")
def student_detail(id:int):
    student=delete_student(id)
    return student



@app.get("/teachers")
def list_teacher():
    teachers=get_teachers([{
        "name":"Mugo",
        "school": "AkiraChix",
        "email":"muthoni@gmail",
        "language":"Python",
        "teacher_id":7828
    }])
    return teachers



class Teacher(BaseModel):
    name:str
    school:str
    email:str
    language:str
    teacher_id:int



@app.post("/teachers")   
def register_teacher(teacher:Teacher):
    add_teacher(teacher.name, teacher.school, teacher.email, teacher.language, teacher.teacher_id)
    get_teachers()
    return teacher




@app.get("teachers/{id}")
def teacher_detail(id:int):
    teacher=get_teacher()
    return teacher


@app.put("teachers/{id}")
def teacher_detail(id:int):
    teacher=put_teacher(id)
    return teacher


@app.delete("teachers/{id}")
def teacher_detail(id:int):
    teacher=delete_teacher(id)
    return teacher



@app.get("/courses")
def list_couse():
    courses=get_courses([{
        "name":"Computer science",
        "course_id": 109,
        "duration":4,
        "department":"Engineering",
        "no_of_instructors":21
    }])
    return courses


class Course(BaseModel):
    name:str
    course_id:int
    duration:int
    department:str
    no_of_instructors:int








@app.post("/courses")   
def register_course(course:Course):
    add_course(course.name, course.course_id, course.duration, course.department, course.no_of_instructors)
    get_course()
    return course




@app.get("courses/{id}")
def course_detail(id:int):
    course=get_course(id)
    return course


@app.put("courses/{id}")
def course_detail(id:int):
    course=put_course(id)
    return course


@app.delete("courses/{id}")
def course_detail(id:int):
    course=delete_course(id)
    return course



    