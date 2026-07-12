from fastapi import APIRouter
from schemas.teacher import Teacher
from repository.teacher import(
    add_teacher,
    get_teachers,
    get_teacher,
    put_teacher,
    delete_teacher
    )
router=APIRouter(prefix="/teachers", tags=["teachers"]) 


@router.get("")
def list_teacher():
    teachers=get_teachers([{
        "name":"Mugo",
        "school": "AkiraChix",
        "email":"muthoni@gmail",
        "language":"Python",
        "teacher_id":7828
    }])
    return teachers







@router.post("")   
def register_teacher(teacher:Teacher):
    add_teacher(teacher.name, teacher.school, teacher.email, teacher.language, teacher.teacher_id)
    get_teachers()
    return teacher




@router.get("/{id}")
def teacher_detail(id:int):
    teacher=get_teacher()
    return teacher


@router.put("/{id}")
def teacher_detail(id:int):
    teacher=put_teacher(id)
    return teacher


@router.delete("/{id}")
def teacher_detail(id:int):
    teacher=delete_teacher(id)
    return teacher