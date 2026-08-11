import sqlite3

connection = sqlite3.connect("career_system.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        track TEXT NOT NULL,
        required_subjects TEXT NOT NULL,
        min_grade TEXT NOT NULL,
        jamb_combination TEXT NOT NULL,
        riasec_type TEXT NOT NULL
    )
""")

connection.commit()
print("Careers table created successfully!")

connection.close()