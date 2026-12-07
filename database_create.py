import sqlite3 

conn = sqlite3.connect("college.db")

cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS students")

cursor.execute( """
    CREATE TABLE students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        course TEXT,
        city TEXT, 
        marks INTEGER
    )
"""
)

bulk_data = [
    ("Aman","BSc","Jaipur",78),
    ("Priya","BCA","Pali",88),
    ("Rahul","BSc","Jodhpur",45),
    ("Sneha","BSc","Pali",92),
    ("Karan","BCA","Jaipur",30),
    ("Meera","BCA","Jaipur",67)
]

cursor.executemany("INSERT INTO students (name,course,city,marks) VALUES (?,?,?,?)",bulk_data)



conn.commit()
conn.close()



