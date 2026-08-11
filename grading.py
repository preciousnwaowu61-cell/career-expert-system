GRADE_POINTS = {
    "A1": 9,
    "B2": 8,
    "B3": 7,
    "C4": 6,
    "C5": 5,
    "C6": 4,
    "D7": 3,
    "E8": 2,
    "F9": 1,
}


def grade_to_point(grade):
    return GRADE_POINTS.get(grade, 0)


if __name__ == "__main__":
    print(grade_to_point("A1"))
    print(grade_to_point("C6"))
    print(grade_to_point("F9"))
    print(grade_to_point("XX"))