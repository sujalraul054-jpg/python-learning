# Python Dictionary Practice

student = {
    "name": "Rahul",
    "age": 20,
    "branch": "CSE",
    "marks": 85
}

# Display dictionary
print("Student Details:", student)

# Access values
print("Name:", student["name"])
print("Marks:", student["marks"])

# Add a new key
student["city"] = "Mumbai"
print("After adding city:", student)

# Update marks
student["marks"] = 90
print("Updated marks:", student)

# Remove a key
student.pop("age")
print("After removing age:", student)

# Display all keys and values
for key, value in student.items():
    print(key, ":", value)