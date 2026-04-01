## 📌 Project Overview
The **Student Grade Calculator** is a Python program that takes a student's name and marks as input and assigns a grade based on predefined criteria. It also displays encouraging messages based on performance.

This project helps beginners understand core Python concepts like:
- If-else statements
- Loops
- Functions
- Input validation

---

## 🎯 Objectives
- Accept student name and marks
- Validate marks (0–100 only)
- Assign grades using conditions
- Display encouraging messages

---

## 🧠 Grading Logic

| Marks Range | Grade | Message |
|------------|------|---------|
| 90–100     | A    | Excellent! Keep shining! 🌟 |
| 80–89      | B    | Very Good! Keep it up! 👍 |
| 70–79      | C    | Good effort! Keep improving! 💪 |
| 60–69      | D    | You can do better! Keep trying! 📘 |
| 0–59       | F    | Don't give up! Practice more! 🔁 |

---

## ⚙️ Setup Instructions

### 1. Install Python
Download Python: https://www.python.org/downloads/

### 2. Run the Program
```bash
python grade_calculator.py
````

---

## 📂 Project Structure

```
student-grade-calculator/
│
├── README.md
├── grade_calculator.py
├── test_cases.txt
└── screenshots/
```

---

## 💻 Code Explanation

### Function

* `calculate_grade(marks)` → Returns grade and message

### Input Validation

* Uses `while` loop
* Ensures marks are between 0–100

### Logic Used

* `if-elif-else` statements for grading

---

## 🧪 Sample Output

```
Enter student name: Priya
Enter marks (0-100): 85

📊 RESULT FOR PRIYA:
Marks: 85/100
Grade: B
Message: Very Good! Keep it up! 👍
```

---

## 🧪 Test Cases

| Marks | Grade   |
| ----- | ------- |
| 95    | A       |
| 82    | B       |
| 75    | C       |
| 65    | D       |
| 40    | F       |
| 120   | Invalid |
| -10   | Invalid |

---

## 🔍 Technical Details

* Language: Python
* Concepts: If-else, loops, functions, validation

---

## ✅ Conclusion

This project builds a strong foundation in Python programming by combining logic, validation, and user interaction.
