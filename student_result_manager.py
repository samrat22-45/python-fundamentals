# Mini project: Student Result Manager
# Uses input/output, variables, lists, loops, conditions and functions.

def calculate_grade(marks):
    if marks >= 75:
        return "Distinction"
    elif marks >= 60:
        return "First Class"
    elif marks >= 40:
        return "Pass"
    return "Fail"

def main():
    students = []
    count = int(input("How many students? "))

    for index in range(count):
        print("\nStudent", index + 1)
        name = input("Enter name: ")
        marks = float(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Invalid marks. Enter a value from 0 to 100.")
            continue

        students.append({
            "name": name,
            "marks": marks,
            "grade": calculate_grade(marks)
        })

    print("\n----- STUDENT RESULT REPORT -----")
    for student in students:
        print(
            student["name"],
            "| Marks:", student["marks"],
            "| Grade:", student["grade"]
        )

if __name__ == "__main__":
    main()
