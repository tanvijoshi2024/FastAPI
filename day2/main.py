from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId 
app=FastAPI()
class Student(BaseModel):
    name:str
    email:str
    course:str
class StudentUpdate(BaseModel):
    name:str | None=None
    email:str | None=None
    course:str | None=None  

client=MongoClient("mongodb://localhost:27017/")
db = client["student_db"]
students_collection = db["Students"]

@app.get("/")
def greet():
    return{
        "message":"welcome"
    }
@app.get("/health")
def health():
    try:
        client.admin.command("ping")
        return{
            "message":"Connected successfully"
            }
    except Exception as e:
        return{
            "result":"connection failed",
            "error":str(e)
        }

@app.post("/student")
def insert_student(student:Student):
    #result = students_collection.insert_one(student.model_dump()) 
    #result=student_collection.insert_ont(student.name,student.email,student.course)
    #collection.insert_one(dict(student))
    student_dict= {
        "name": student.name,
        "email": student.email,
        "course": student.course
    }
    result=students_collection.insert_one(student_dict)
    return{# it can be null
            "message":"Student entered successfully",
            "student_id":str(result.inserted_id)
        }

def format_student(student):
    return{
        "id":str(student['_id']),
        "name":student["name"],
        "email":student["email"],
        "course":student["course"]
    }
@app.get("/student")
def read():
    students = students_collection.find()
    result = []
    for student in students:
        result.append(format_student(student))
    return result
    



