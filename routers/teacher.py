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
    teachers=get_teachers()
    return teachers







@router.post("")   
def register_teacher(teacher:Teacher):
    new_teacher=add_teacher(
        teacher.name, 
        teacher.school, 
        teacher.email, 
        teacher.language, 
        teacher.teacher_id
        )   
    return new_teacher




@router.get("/{id}")
def get_teacher_detail(id:int):
    teacher=get_teacher(id)
    return teacher


@router.put("/{id}")
def update_teacher_detail(id:int, teacher: Teacher):
    updated_teacher=put_teacher(id,teacher)
    return updated_teacher


@router.delete("/{id}")
def remove_teacher_detail(id:int):
    result=delete_teacher(id)
    return result