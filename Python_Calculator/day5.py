
def calculate_grade(marks):
    if marks >= 90:
        return "Grade A"
    elif marks >= 75:
        return "Grade B"
    elif marks >= 50:
        return "Grade C"
    else:
        return "Fail"
student_name = input("Enter student name: ")
while True:
    marks = int(input("Enter marks (0-100): "))
    if 0 <= marks <= 100:
        break
    else:
        print("Invalid input! Please enter marks between 0 and 100.")
grade = calculate_grade(marks)
print("\n----- RESULT -----")
print("Student Name:", student_name)
print("Marks:", marks)
print("Grade:", grade)