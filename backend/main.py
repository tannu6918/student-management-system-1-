import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


from fastapi import FastAPI, HTTPException
from models import Student, UpdateStudent
from crud import add_student, get_all_students, get_student_by_id, update_student, delete_student

app = FastAPI()

@app.get("/")
async def welcome():
    return {"message": "Student Management API"}

@app.post("/students")
async def create_student(student: Student):
    return await add_student(student)

@app.get("/students")
async def list_students():
    return await get_all_students()

@app.get("/students/{student_id}")
async def get_student(student_id: str):
    student = await get_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.put("/students/{student_id}")
async def modify_student(student_id: str, student: UpdateStudent):
    updated = await update_student(student_id, student)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@app.delete("/students/{student_id}")
async def remove_student(student_id: str):
    deleted = await delete_student(student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}
