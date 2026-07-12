from pydantic import BaseModel


class Course(BaseModel):
    name:str
    course_id:int
    duration:int
    department:str
    no_of_instructors:int