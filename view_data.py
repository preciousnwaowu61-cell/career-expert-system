import sqlite3

connection = sqlite3.connect("career_system.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM careers")
rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()