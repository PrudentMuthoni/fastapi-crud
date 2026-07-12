from fastapi import APIRouter
from schemas.student import Student
from repository.student import(
    add_student,
    get_students,
    get_student,
    put_student,
    delete_student
    )

# tags are optional

router=APIRouter(prefix="/students", tags=["students"]) 


def list_student():
    students=get_students([{
        "name":"Muthoni",
        "age": 12,
        "email":"muthoni@gmail",
        "country":"Kenya",
        "id_number":273647
    }])
    return students





@router.post("")   
def register_student(student:Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)
    get_students()
    return student




@router.get("/{id}")
def student_detail(id:int):
    student=get_student(id)
    return student


@router.put("/{id}")
def student_detail(id:int):
    student=put_student(id)
    return student


@router.delete("/{id}")
def student_detail(id:int):
    student=delete_student(id)
    return student
