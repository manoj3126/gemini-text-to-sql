import os
print("Current working directory:", os.getcwd())

import sqlite3

# Connect to SQLite (creates student.db if not exists)
connection = sqlite3.connect("student.db")

# Create a cursor object
cursor = connection.cursor()

# Create the table (only if it doesn’t exist)
table_info = """
CREATE TABLE IF NOT EXISTS STUDENT (
    NAME VARCHAR(30),
    CLASS VARCHAR(30),
    SECTION VARCHAR(25)
);
"""
cursor.execute(table_info)

# Insert records
records = [
    ('John', 'Data Science', 'A'),
    ('Anita', 'Machine Learning', 'B'),
    ('Ravi', 'Artificial Intelligence', 'C'),
    ('Suman', 'Data Analytics', 'D'),
    ('Priya', 'Deep Learning', 'A'),
    ('Amit', 'Computer Vision', 'B'),
    ('Neha', 'Natural Language Processing', 'C'),
    ('Krish', 'Data Science', 'A'),
    ('Rahul', 'Big Data', 'D'),
    ('Meena', 'Data Engineering', 'A'),
    ('Vikram', 'Data Science', 'B'),
    ('Sneha', 'Machine Learning', 'C'),
    ('Manish', 'Artificial Intelligence', 'D'),
    ('Divya', 'Data Analytics', 'A'),
    ('Karan', 'Deep Learning', 'B'),
    ('Pooja', 'Computer Vision', 'C'),
    ('Rohit', 'Natural Language Processing', 'D'),
    ('Nisha', 'Big Data', 'A'),
    ('Arjun', 'Data Engineering', 'B'),
    ('Simran', 'Data Science', 'C'),
    ('Varun', 'Machine Learning', 'D')
]

# Use executemany() for multiple inserts
cursor.executemany("INSERT INTO STUDENT VALUES (?, ?, ?)", records)

# Commit changes
connection.commit()

# Display all records
print('Inserted records are:')
data = cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)

# Close the connection
connection.close()