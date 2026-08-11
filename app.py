from flask import Flask, render_template, request
from engine import recommend_careers
from grading import grade_to_point

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello World - Flask is working!"


@app.route("/form")
def form():
    return render_template("form.html")


@app.route("/results", methods=["POST"])
def results():
    student_track = request.form.get("track")
    student_riasec_type = request.form.get("riasec_type")

    subject_list = [
        "Mathematics", "English Language", "Biology", "Chemistry",
        "Physics", "Economics", "Government", "Literature-in-English",
        "History", "CRS",
    ]

    student_grades = {}
    for subject in subject_list:
        grade_value = request.form.get(f"grade_{subject}")
        if grade_value:
            student_grades[subject] = grade_value

    recommendations = recommend_careers(student_grades, student_track, student_riasec_type)

    student_grade_points = {}
    for subject, grade in student_grades.items():
        student_grade_points[subject] = grade_to_point(grade)

    top_career = recommendations[0]

    return render_template(
        "results.html",
        recommendations=recommendations,
        student_grade_points=student_grade_points,
        top_career=top_career,
    )


if __name__ == "__main__":
    app.run(debug=True)