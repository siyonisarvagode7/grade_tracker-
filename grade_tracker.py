# Student Grade Tracker

def load_data():
    """Load student data from file"""
    students = {}
    try:
        with open("students.txt", "r") as file:
            for line in file:
                name, grade = line.strip().split(",")
                students[name] = float(grade)
    except FileNotFoundError:
        pass  # File will be created later
    return students


def save_data(students):
    """Save student data to file"""
    with open("students.txt", "w") as file:
        for name, grade in students.items():
            file.write(f"{name},{grade}\n")


def add_student(students):
    name = input("Enter student name: ").title()
    try:
        grade = float(input("Enter student grade (0-100): "))
        if 0 <= grade <= 100:
            students[name] = grade
            print(f"✅ Added {name} with grade {grade}.")
        else:
            print("❌ Grade must be between 0 and 100.")
    except ValueError:
        print("❌ Invalid input. Please enter a number for grade.")


def view_students(students):
    if not students:
        print("No students found.")
        return
    print("\n📋 Student Grades:")
    for name, grade in students.items():
        print(f"- {name}: {grade}")
    print()


def main():
    students = load_data()

    while True:
        print("\n===== 🧮 Student Grade Tracker =====")
        print("1️⃣ Add Student")
        print("2️⃣ View All Students")
        print("3️⃣ Save & Exit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            save_data(students)
            print("💾 Data saved. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
