import sqlite3
from datetime import date

conn = sqlite3.connect("library.db")
cur = conn.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    copies INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS issues(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER,
    student_name TEXT,
    issue_date TEXT,
    returned INTEGER CHECK(returned IN (0,1)),
    FOREIGN KEY(book_id) REFERENCES books(id)
)
""")

conn.commit()




def add_book(title, author, copies):

    cur.execute("""
        INSERT INTO books(title, author, copies)
        VALUES (?, ?, ?)
    """, (title, author, copies))

    conn.commit()




def issue_book(book_id, student_name):

    try:
        cur.execute("BEGIN")

        cur.execute(
            "SELECT title, copies FROM books WHERE id = ?",
            (book_id,)
        )

        book = cur.fetchone()

        if book is None:
            print("Invalid book ID")
            conn.rollback()
            return

        title, copies = book

        if copies == 0:
            print("Not available:", title)
            conn.rollback()
            return

        cur.execute("""
            UPDATE books
            SET copies = copies - 1
            WHERE id = ?
        """, (book_id,))

        cur.execute("""
            INSERT INTO issues
            (book_id, student_name, issue_date, returned)
            VALUES (?, ?, ?, 0)
        """, (book_id, student_name, str(date.today())))

        issue_id = cur.lastrowid

        conn.commit()

        print("Book issued. Issue ID:", issue_id)

    except Exception:
        conn.rollback()
        print("Issue failed")




def return_book(issue_id):

    cur.execute("BEGIN")

    cur.execute("""
        SELECT book_id, returned
        FROM issues
        WHERE id = ?
    """, (issue_id,))

    issue = cur.fetchone()

    if issue is None or issue[1] == 1:
        conn.rollback()
        print("Invalid or already returned issue")
        return

    book_id = issue[0]

    cur.execute("""
        UPDATE issues
        SET returned = 1
        WHERE id = ?
    """, (issue_id,))

    cur.execute("""
        UPDATE books
        SET copies = copies + 1
        WHERE id = ?
    """, (book_id,))

    conn.commit()

    print("Book returned successfully")




def report():

    print("\nAvailable Books:")

    cur.execute("""
        SELECT title, copies
        FROM books
    """)

    for row in cur.fetchall():
        print(row[0], "-", row[1], "copies")

    print("\nPending Issues:")

    cur.execute("""
        SELECT issues.student_name, books.title
        FROM issues
        JOIN books ON issues.book_id = books.id
        WHERE issues.returned = 0
    """)

    for row in cur.fetchall():
        print(row[0], "-", row[1])




add_book("Python Basics", "Rao", 2)
add_book("SQL Guide", "Mehta", 1)
add_book("Web Dev", "Khan", 3)

issue_book(1, "Aman")
issue_book(2, "Priya")
issue_book(2, "Rahul")
issue_book(1, "Sneha")

return_book(1)
return_book(1)

report()

conn.close()