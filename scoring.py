from grading import grade_to_point


def calculate_match_percentage(academic_score, interest_score, department_score):
    match_percent = (
        (0.50 * academic_score) +
        (0.30 * interest_score) +
        (0.20 * department_score)
    ) * 100
    return round(match_percent, 2)


def calculate_academic_score(required_subjects_str, min_grade, student_grades):
    required_subjects = [s.strip() for s in required_subjects_str.split(",")]
    min_points = grade_to_point(min_grade)

    subjects_met = 0

    for subject in required_subjects:
        alternatives = [alt.strip() for alt in subject.split("/")]

        met_this_requirement = False
        for alt in alternatives:
            student_grade = student_grades.get(alt)
            if student_grade is not None:
                student_points = grade_to_point(student_grade)
                if student_points >= min_points:
                    met_this_requirement = True
                    break

        if met_this_requirement:
            subjects_met += 1

    if len(required_subjects) == 0:
        return 0.0

    return subjects_met / len(required_subjects)

def calculate_interest_score(student_riasec_type, career_riasec_type):
    if student_riasec_type == career_riasec_type:
        return 1.0
    return 0.0


def calculate_department_score(student_track, career_track):
    if student_track == career_track:
        return 1.0
    return 0.0

if __name__ == "__main__":
    print(calculate_match_percentage(1.0, 1.0, 1.0))
    print(calculate_match_percentage(0.67, 0.5, 1.0))
    print(calculate_match_percentage(0.0, 0.0, 0.0))

    sample_student = {
        "Biology": "B2",
        "Chemistry": "C4",
        "Physics": "C6",
        "English Language": "B3",
    }

    score = calculate_academic_score(
        "Biology, Chemistry, Physics, English Language",
        "C6",
        sample_student
    )
    print(score)

    print(calculate_interest_score("Investigative", "Investigative"))
    print(calculate_interest_score("Artistic", "Investigative"))
    print(calculate_department_score("Science", "Science"))
    print(calculate_department_score("Arts", "Science"))