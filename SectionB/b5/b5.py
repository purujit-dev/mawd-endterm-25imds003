from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import sqlite3

app = FastAPI()

# Connect static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Connect templates folder
templates = Jinja2Templates(directory="templates")


@app.get("/students/{student_id}", response_class=HTMLResponse)
def student_detail(request: Request, student_id: int):

    conn = sqlite3.connect("college.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()
    conn.close()

    if student is None:
        return templates.TemplateResponse(
            "not_found.html",
            {
                "request": request
            },
            status_code=404
        )

    return templates.TemplateResponse(
        "detail.html",
        {
            "request": request,
            "student": student
        }
    )

