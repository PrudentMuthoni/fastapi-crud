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
def list_couse():
    courses=get_courses([{
        "name":"Computer science",
        "course_id": 109,
        "duration":4,
        "department":"Engineering",
        "no_of_instructors":21
    }])
    return courses



@router.post("/{id}")   
def register_course(course:Course):
    add_course(course.name, course.course_id, course.duration, course.department, course.no_of_instructors)
    get_course()
    return course




@router.get("/{id}")
def course_detail(id:int):
    course=get_course(id)
    return course


@router.put("/{id}")
def course_detail(id:int):
    course=put_course(id)
    return course


@router.delete("/{id}")
def course_detail(id:int):
    course=delete_course(id)
    return course
