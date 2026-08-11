import sqlite3

connection = sqlite3.connect("career_system.db")
cursor = connection.cursor()

cursor.execute("PRAGMA table_info(careers)")
columns = cursor.fetchall()

for column in columns:
    print(column)

connection.close()