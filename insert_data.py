import sqlite3

connection = sqlite3.connect("career_system.db")
cursor = connection.cursor()

cursor.execute("""
    INSERT INTO careers (name, track, required_subjects, min_grade, jamb_combination, riasec_type)
    VALUES (?, ?, ?, ?, ?, ?)
""", ("Medicine", "Science", "Biology, Chemistry, Physics, English Language", "C6", "Biology, Chemistry, Physics", "Investigative"))

connection.commit()
print("Medicine added successfully!")

connection.close()