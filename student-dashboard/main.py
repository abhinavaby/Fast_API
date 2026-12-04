

from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Student data format
class Student(BaseModel):
    name: str
    age: int


# MySQL connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Appu123kh#",
        database="student_db"
    )


# GET API - Retrieve students
@app.get("/students")
def get_students():

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM students")

    result = cursor.fetchall()

    students = []

    for row in result:
        students.append({
            "id": row[0],
            "name": row[1],
            "age": row[2]
        })

    cursor.close()
    db.close()

    return students


# POST API - Add a student
@app.post("/students")
def add_student(student: Student):

    db = get_db_connection()
    cursor = db.cursor()

    sql = "INSERT INTO students (name, age) VALUES (%s, %s)"

    values = (student.name, student.age)

    cursor.execute(sql, values)

    db.commit()

    new_id = cursor.lastrowid

    cursor.close()
    db.close()

    return {
        "message": "Student added successfully",
        "id": new_id,
        "name": student.name,
        "age": student.age
    }

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    db.commit()

    deleted = cursor.rowcount

    cursor.close()
    db.close()

    if deleted == 0:
        return {"message": "Student not found"}

    return {"message": "Student deleted successfully"}
