def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student(students):
    name = input("Student name: ").strip()

    if not name:
        print("Name cannot be blank.")
        return

    if any(student["name"].casefold() == name.casefold() for student in students):
        print("That student name already exists.")
        return

    try:
        mark = float(input("Mark (0–100): "))
    except ValueError:
        print("Please enter a number for the mark.")
        return

    if not 0 <= mark <= 100:
        print("Mark must be between 0 and 100.")
        return

    students.append({
        "name": name,
        "mark": mark,
        "grade": get_grade(mark),
    })
    print(f"Added {name}.")


def show_results(students):
    if not students:
        print("No students have been added yet.")
        return

    name_width = max(4, max(len(student["name"]) for student in students))

    print(f"\n{'Name':<{name_width}}  {'Mark':>6}  {'Grade':>5}")
    print(f"{'-' * name_width}  {'-' * 6}  {'-' * 5}")

    for student in students:
        print(
            f"{student['name']:<{name_width}}  "
            f"{student['mark']:>6.1f}  "
            f"{student['grade']:>5}"
        )

    marks = [student["mark"] for student in students]
    average = sum(marks) / len(marks)

    print(
        f"\nAverage: {average:.1f}  | "
        f"Highest: {max(marks):.0f} | "
        f"Lowest: {min(marks):.0f}"
    )


def main():
    students = []

    while True:
        print("\nMenu: add | show | quit")
        choice = input("Choose an option: ").strip().lower()

        if choice == "add":
            add_student(students)
        elif choice == "show":
            show_results(students)
        elif choice == "quit":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter add, show, or quit.")


if __name__ == "__main__":
    main()