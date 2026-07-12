from pydantic import BaseModel

class Teacher(BaseModel):
    name:str
    school:str
    email:str
    language:str
    teacher_id:int