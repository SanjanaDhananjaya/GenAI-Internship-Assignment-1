def run():
    marks = []
    for i in range(5):
        marks.append(float(input(f"Enter marks for subject {i+1}: ")))

    total = sum(marks)
    percent = total / 5

    if percent >= 90:
        grade = "A+"
    elif percent >= 80:
        grade = "A"
    elif percent >= 70:
        grade = "B"
    elif percent >= 60:
        grade = "C"
    elif percent >= 50:
        grade = "D"
    else:
        grade = "F"

    result = "Pass" if all(m >= 40 for m in marks) else "Fail"

    print("Total:", total)
    print("Percentage:", percent)
    print("Grade:", grade)
    print("Result:", result)