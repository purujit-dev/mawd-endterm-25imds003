from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/students")
def get_students(city: str = None, min_marks: int = None):

    conn = sqlite3.connect("college.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    query = "SELECT * FROM students WHERE 1=1"
    params = []

    if city is not None:
        query += " AND city = ?"
        params.append(city)

    if min_marks is not None:
        query += " AND marks >= ?"
        params.append(min_marks)

    cursor.execute(query, params)

    students = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return students 

''' 
[{      "id": 4,
        "name": "Sneha",
        "course": "BSc",
        "city": "Pali",
        "marks": 92 
        }]

'''