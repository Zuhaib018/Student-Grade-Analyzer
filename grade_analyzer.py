PASS_MARK = 50  # change to match your course


def get_grade(score):
    for limit, grade in ((80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if score >= limit:
            return grade
    return "F"


def get_number(prompt, low, high, kind=float):
    while True:
        try:
            value = kind(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a number from {low} to {high}.")


def get_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This cannot be empty.")


def add_student(subjects):
    name = get_text("\nStudent name: ")
    marks = {s: get_number(f"  {s} marks (0-100): ", 0, 100) for s in subjects}
    return {"name": name, "marks": marks}


def analyze(student):
    marks = student["marks"].values()
    total = sum(marks)
    average = total / len(marks)
    passed = all(m >= PASS_MARK for m in marks)  # must pass every subject
    grade = get_grade(average) if passed else "F"
    return total, average, grade, "PASS" if passed else "FAIL"


def show_report(students):
    for student in students:
        total, average, grade, status = analyze(student)
        print("\n" + "=" * 30)
        print("Name:", student["name"])
        for subject, mark in student["marks"].items():
            print(f"  {subject:<15}{mark:>6.1f}")
        print(f"Total: {total:.1f} / {len(student['marks']) * 100}")
        print(f"Average: {average:.2f}  Grade: {grade}  Status: {status}")

    top = max(students, key=lambda s: analyze(s)[1])
    print(f"\nTop student: {top['name']}")


def main():
    print("Student Grade Analyzer")
    count = get_number("Number of subjects (1-10): ", 1, 10, int)
    subjects = []
    while len(subjects) < count:
        subject = get_text(f"Subject {len(subjects) + 1} name: ")
        if subject in subjects:
            print("Subject already added.")
        else:
            subjects.append(subject)

    total_students = get_number("Number of students (1-100): ", 1, 100, int)
    students = [add_student(subjects) for _ in range(total_students)]
    show_report(students)


if __name__ == "__main__":
    main()
