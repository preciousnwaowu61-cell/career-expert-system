import sqlite3
from scoring import (
    calculate_academic_score,
    calculate_interest_score,
    calculate_department_score,
    calculate_match_percentage,
)


def get_all_careers():
    connection = sqlite3.connect("career_system.db")
    cursor = connection.cursor()
    cursor.execute("SELECT name, track, required_subjects, min_grade, jamb_combination, riasec_type FROM careers")
    careers = cursor.fetchall()
    connection.close()
    return careers


def recommend_careers(student_grades, student_track, student_riasec_type):
    careers = get_all_careers()
    results = []

    for career in careers:
        name, track, required_subjects, min_grade, jamb_combination, riasec_type = career

        academic_score = calculate_academic_score(required_subjects, min_grade, student_grades)
        interest_score = calculate_interest_score(student_riasec_type, riasec_type)
        department_score = calculate_department_score(student_track, track)

        match_percent = calculate_match_percentage(academic_score, interest_score, department_score)

        results.append({
            "career": name,
            "match_percent": match_percent,
            "jamb_combination": jamb_combination,
            "academic_score": academic_score,
            "interest_score": interest_score,
            "department_score": department_score,
        })

    results.sort(key=lambda r: r["match_percent"], reverse=True)
    return results


if __name__ == "__main__":
    sample_student_grades = {
        "Biology": "B2",
        "Chemistry": "C4",
        "Physics": "C6",
        "Mathematics": "B3",
        "English Language": "B3",
    }

    recommendations = recommend_careers(sample_student_grades, "Science", "Investigative")

    for r in recommendations:
        print(r["career"], "-", r["match_percent"], "%")