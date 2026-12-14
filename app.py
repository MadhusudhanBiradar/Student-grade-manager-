print("=" * 50)
print("Student grade Management System".center(50))
print("=" * 50)

n = int(input("Enter the number of students: "))
Students = []
names = []
rolls = []
marks = []

for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    name = input("Enter the name of the Student: ").strip().title()
    roll = input("Enter the roll number: ").strip()
    m1 = float(input("Enter the marks of subject 1 : "))
    m2 = float(input("Enter the marks of subject 2 : "))
    m3 = float(input("Enter the marks of subject 3 : "))
    m4 = float(input("Enter the marks of subject 4 : "))
    m5 = float(input("Enter the marks of subject 5 : "))

    mark = [m1, m2, m3, m4, m5]
    names.append(name)
    rolls.append(roll)
    marks.append(mark)

    total = sum(mark)
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    elif percentage >= 40:
        grade = "E"
    else:
        grade = "F"

    status = "Fail" if grade == "F" else "Pass"

    student_data = {
        "name": name,
        "roll": roll,
        "mark": mark,
        "percentage": percentage,
        "grade": grade,
        "status": status,
        "total": total,
    }
    Students.append(student_data)

print("\n" + "=" * 50)
print("Grade report".center(50))
print("=" * 50)

for s in Students:
    print("Name :", s["name"])
    print("Roll No :", s["roll"])
    print("Marks :", s["mark"])
    print(f"Total : {s['total']:.2f} | Percentage : {s['percentage']:.2f}%")
    print(f"Grade : {s['grade']} | Status : {s['status']}")
    print("-" * 50)

print("\n" + "=" * 50)
print("Class Statistics".center(50))
print("=" * 50)

total_students = len(Students)
passed = 0
failed = 0

for s in Students:
    if s["status"] == "Pass":
        passed += 1
    else:
        failed += 1

percentages = [s["percentage"] for s in Students]
class_average = sum(percentages) / total_students
highest_percentage = max(percentages)
lowest_percentage = min(percentages)

print(f"Total Students: {total_students}")
print(f"Passed: {passed}")
print(f"Failed: {failed}\n")
print(f"Class Average: {class_average:.2f}%")
print(f"Highest Percentage: {highest_percentage:.2f}%")
print(f"Lowest Percentage: {lowest_percentage:.2f}%")