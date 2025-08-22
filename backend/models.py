from pydantic import BaseModel

class Student(BaseModel):
    name: str
    roll_no: int
    department: str

class UpdateStudent(BaseModel):
    name: str | None = None
    roll_no: int | None = None
    department: str | None = None
