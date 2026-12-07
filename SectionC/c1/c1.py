import sqlite3 

conn = sqlite3.connect("library.db")

cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS books")

cursor.execute(""" 
    CREATE TABLE books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        copies INTEGER
    )
    """
)

cursor.execute("""
    CREATE TABLE issues(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER, 
        student_name TEXT NOT NULL,
        issue_date DATE NOT NULL,
        returned 
    )

""")
