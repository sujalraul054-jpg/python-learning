# Python List Practice

students = ["Rahul", "Amit", "Priya", "Neha"]

# Display students
print("Students:", students)

# Add a student
students.append("Karan")
print("After adding:", students)

# Remove a student
students.remove("Amit")
print("After removing:", students)

# Sort the list
students.sort()
print("Sorted list:", students)

# Count students
print("Total students:", len(students))

# Search for a student
if "Priya" in students:
    print("Priya is present")
else:
    print("Priya is absent")