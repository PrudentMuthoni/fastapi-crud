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

@router.get("")
def list_student():
    students=get_students()
    return students





@router.post("")   
def register_student(student:Student):
    new_student=add_student(
        student.name, 
        student.age, 
        student.email, 
        student.country, 
        student.id_number
        )    
    return new_student




@router.get("/{id}")
def get_student_detail(id:int):
    student=get_student(id)
    return student


@router.put("/{id}")
def update_student_detail(id:int, student: Student):
    updated_student=put_student(id, student)
    return updated_student


@router.delete("/{id}")
def remove_student_detail(id:int):
    result=delete_student(id)
    return result
