students = {
    "Rahul": [78, 85, 90],
    "Aman": [65, 72, 80],
    "Priya": [92, 88, 95],
    "Sujal": [85, 90, 87]
}
results=[]
for name, marks in students.items():
    total = sum(marks)
    average = total / len(marks)

    print(name)
    print("Total:", total)
    print("Average:", average)
    
    percentage = (total / 300) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "D"
    print("Percentage:", percentage)
    print("Grade:", grade)
    print("----------------")
    results.append({
            "name": name,
            "total": total,
            "average": average,
            "grade": grade
            })
topper = max(students, key=lambda name: sum(students[name]))


print("Topper:", topper)
print("Topper's marks:", sum(students[topper]))
total_marks = 0
total_students = len(students)

for marks in students.values():
    total_marks += sum(marks)

class_average = total_marks / (total_students * 3)

print("\nClass Average:", class_average)
print("\n--- Saved Student Records ---")
print(results)
