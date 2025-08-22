from database import students_collection
from models import Student, UpdateStudent
from bson import ObjectId

def student_serializer(student) -> dict:
    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "roll_no": student["roll_no"],
        "department": student["department"],
    }

async def add_student(student: Student):
    student_data = student.dict()
    result = await students_collection.insert_one(student_data)
    return student_serializer(await students_collection.find_one({"_id": result.inserted_id}))

async def get_all_students():
    students = []
    async for student in students_collection.find():
        students.append(student_serializer(student))
    return students

async def get_student_by_id(student_id: str):
    student = await students_collection.find_one({"_id": ObjectId(student_id)})
    return student_serializer(student) if student else None

async def update_student(student_id: str, update_data: UpdateStudent):
    update_dict = {k: v for k, v in update_data.dict().items() if v is not None}
    await students_collection.update_one({"_id": ObjectId(student_id)}, {"$set": update_dict})
    return await get_student_by_id(student_id)

async def delete_student(student_id: str):
    result = await students_collection.delete_one({"_id": ObjectId(student_id)})
    return result.deleted_count > 0
