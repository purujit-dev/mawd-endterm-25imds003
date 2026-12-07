from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import sqlite3

app = FastAPI()


class Student(BaseModel):
    name: str
    course: str
    city: str
    marks: int = Field(ge=0, le=100)


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name = ?, course = ?, city = ?, marks = ?
        WHERE id = ?
        """,
        (student.name, student.course, student.city,
         student.marks, student_id)
    )

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    conn.commit()
    conn.close()

    return {
        "message": "Student updated successfully",
        "student_id": student_id
    }


"""
IF marks=150  then :- 
FastAPI returns 422 Unprocessable Entity because Pydantic validation fails.

"""