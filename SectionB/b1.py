# --------------------------------------------
# B1 
# ---------------------------------------------
import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT
        city,
        COUNT(*) AS total_students,
        ROUND(AVG(marks), 1) AS average_marks
    FROM students
    GROUP BY city
    ORDER BY average_marks DESC
""")

result = cursor.fetchall()

for row in result:
    print(row)

conn.close()

# ('Pali', 2, 90.0)
# ('Jaipur', 3, 58.3)
# ('Jodhpur', 1, 45.0)


# --------------------------------------------------------------------------
# B2(i)
#---------------------------------------------------------------------------

def search_students(conn, text):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, city
        FROM students
        WHERE name LIKE ?
    """, ('%' + text + '%',))

    return cursor.fetchall()

result = search_students(conn, "ra")

for row in result:
    print(row)

# --------------------------------------------------------------
# B3 
# --------------------------------------------------------------


