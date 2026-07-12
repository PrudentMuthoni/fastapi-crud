from fastapi import APIRouter
from schemas.course import Course
from repository.course import(
    add_course,
    get_courses,
    get_course,
    put_course,
    delete_course
    )

router=APIRouter(prefix="/courses", tags=["courses"]) 


@router.get("")
def list_course():
    courses=get_courses(id)
    return courses



@router.post("")   
def register_course(course:Course):
    new_course= add_course(
        course.name, 
        course.course_id, 
        course.duration, 
        course.department, 
        course.no_of_instructors
        )    
    return new_course




@router.get("/{id}")
def get_course_detail(id:int):
    course=get_course(id)
    return course


@router.put("/{id}")
def update_course_detail(id:int, course: Course):
    updated_course=put_course(id, course)
    return updated_course


@router.delete("/{id}")
def remove_course(id:int):
    result=delete_course(id)
    return result
