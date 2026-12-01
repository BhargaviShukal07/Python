
import sqlite3

# Connect to database
con = sqlite3.connect("student.db")

# Create cursor
cur = con.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    rollno INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
)
""")

# Insert records
cur.execute("INSERT OR REPLACE INTO students VALUES (101, 'Bhargavi', 85)")
cur.execute("INSERT OR REPLACE INTO students VALUES (102, 'Keval', 90)")

# Display records
print("Student Records:")
cur.execute("SELECT * FROM students")

for row in cur.fetchall():
    print(row)

# Update record
cur.execute("UPDATE students SET marks = 95 WHERE rollno = 101")

# Display updated records
print("\nUpdated Records:")
cur.execute("SELECT * FROM students")

for row in cur.fetchall():
    print(row)

# Delete record
cur.execute("DELETE FROM students WHERE rollno = 102")

# Save changes
con.commit()

# Close connection
con.close()

print("\nDatabase operations completed successfully.")
