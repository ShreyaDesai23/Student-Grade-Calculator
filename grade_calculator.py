# Student Grade Calculator

def calculate_grade(marks):
    """Function to calculate grade and return message"""
    if 90 <= marks <= 100:
        return "A", "Excellent! Keep shining! 🌟"
    elif 80 <= marks <= 89:
        return "B", "Very Good! Keep it up! 👍"
    elif 70 <= marks <= 79:
        return "C", "Good effort! Keep improving! 💪"
    elif 60 <= marks <= 69:
        return "D", "You can do better! Keep trying! 📘"
    else:
        return "F", "Don't give up! Practice more! 🔁"


def get_valid_marks():
    """Function to get valid marks between 0 and 100"""
    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Invalid input! Marks should be between 0 and 100.")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")


def main():
    print("🎓 STUDENT GRADE CALCULATOR 🎓")

    name = input("Enter student name: ")

    marks = get_valid_marks()

    grade, message = calculate_grade(marks)

    print("\n📊 RESULT FOR", name.upper() + ":")
    print(f"Marks: {marks}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")


# Run the program
if __name__ == "__main__":
    main()