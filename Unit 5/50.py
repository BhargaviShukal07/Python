
import sqlite3

# Connect to database
conn = sqlite3.connect("college.db")
cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS student(
    rollno INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
)
""")

# Insert records
cur.execute("INSERT INTO student VALUES(101, 'Bhargavi', 85)")
cur.execute("INSERT INTO student VALUES(102, 'Keval', 90)")

# Display records
print("Student Records:")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)

# Update record
cur.execute("UPDATE student SET marks=95 WHERE rollno=101")

# Delete record
cur.execute("DELETE FROM student WHERE rollno=102")

# Display updated records
print("\nUpdated Records:")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)

# Save changes
conn.commit()

# Close connection
conn.close()

print("\nDatabase connected successfully!")
