import sqlite3

connection = sqlite3.connect("career_system.db")
cursor = connection.cursor()

careers = [
    ("Nursing", "Science", "Biology, Chemistry, Physics/Mathematics, English Language", "C6", "Biology, Chemistry, Physics", "Social"),
    ("Pharmacy", "Science", "Biology, Chemistry, Physics, Mathematics, English Language", "C6", "Biology, Chemistry, Physics", "Investigative"),
    ("Civil Engineering", "Science", "Mathematics, Physics, Chemistry, English Language", "C6", "Mathematics, Physics, Chemistry", "Realistic"),
    ("Computer Science", "Science", "Mathematics, Physics, Chemistry/Biology, English Language", "C6", "Mathematics, Physics, Chemistry", "Investigative"),
    ("Law", "Arts", "English Language, Literature-in-English, Government/History, 2 other Arts subjects", "C6", "Literature-in-English, Government, any Arts subject", "Social"),
    ("Mass Communication", "Arts", "English Language, Literature-in-English, Government/CRS, 2 other subjects", "C6", "Literature-in-English, Government/CRS, any subject", "Artistic"),
    ("English Studies", "Arts", "English Language, Literature-in-English, 3 other Arts subjects", "C6", "Literature-in-English, Government/CRS, any Arts subject", "Artistic"),
    ("History and International Studies", "Arts", "English Language, History, 3 other Arts/Social Science subjects", "C6", "History, Government, any Arts subject", "Social"),
    ("Theatre Arts", "Arts", "English Language, Literature-in-English, 2 Arts subjects", "C6", "Literature-in-English, Government/CRS, any Arts subject", "Artistic"),
    ("Accounting", "Commercial", "English Language, Mathematics, Economics, 2 other subjects", "C6", "Mathematics, Economics, any Social Science subject", "Conventional"),
    ("Business Administration", "Commercial", "English Language, Mathematics, Economics, 2 other subjects", "C6", "Mathematics, Economics, any Social Science subject", "Enterprising"),
    ("Economics", "Commercial", "English Language, Mathematics, Economics, 2 other subjects", "C6", "Mathematics, Economics, any Social Science subject", "Investigative"),
    ("Banking and Finance", "Commercial", "English Language, Mathematics, Economics, 2 other subjects", "C6", "Mathematics, Economics, any Social Science subject", "Enterprising"),
]

cursor.executemany("""
    INSERT INTO careers (name, track, required_subjects, min_grade, jamb_combination, riasec_type)
    VALUES (?, ?, ?, ?, ?, ?)
""", careers)

connection.commit()
print(f"{cursor.rowcount} careers added successfully!")

connection.close()