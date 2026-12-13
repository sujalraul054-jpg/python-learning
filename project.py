import csv
import pandas as pd
import matplotlib.pyplot as plt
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

    # print(name)
    # print("Total:", total)
    # print("Average:", average)
    
    percentage = (total / 300) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "D"
    # print("Percentage:", percentage)
    # print("Grade:", grade)
    # print("----------------")
    results.append({
            "name": name,
            "total": total,
            "average": average,
            "grade": grade
            })
topper = max(students, key=lambda name: sum(students[name]))


# print("Topper:", topper)
# print("Topper's marks:", sum(students[topper]))
total_marks = 0
total_students = len(students)

for marks in students.values():
    total_marks += sum(marks)

class_average = total_marks / (total_students * 3)

# print("\nClass Average:", class_average)
# print("\n--- Saved Student Records ---")
# print(results)
with open("student_results.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "total", "average", "grade"]
    )

    writer.writeheader()
    writer.writerows(results)

print("Student records saved successfully!")
df = pd.read_csv("student_results.csv")
print("\n--- First 5 Records ---")
print(df.head())
print("\n--- Dataset Information ---")
df.info()
print("\n--- Summary ---")
print(df.describe())
print("\n--- Null Values ---")
print(df.isnull().sum())
print("\n--- Data Analysis ---")
print(df.round(2))
print("Duplicated rows: ",df.duplicated().sum())
print(df["grade"].unique())
print(df["grade"].value_counts())
print(df.groupby("grade")["total"].mean())
print("\n--- Students Ranked BY Total Marks ---")
ranked = df.sort_values(by="total",ascending=False)
print(ranked[["name","total","average","grade"]].round(2).to_string(index=False))
print("\nAverage Marks:", round(df["average"].mean(),2))
print("Highest Marks:", df["total"].max())
print("Lowest Marks:", df["total"].min())

print(df[df["total"]>250])
#chart1
plt.figure()
plt.bar(df["name"], df["total"])
for i, value in enumerate(df["total"]):
    plt.text(i, value, str(value), ha="center")
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Total Marks")
#chart2
plt.figure()
plt.bar(df["name"], df["average"])
for i, value in enumerate(df["average"]):
    plt.text(i, value, str(round(value,2)), ha="center")
plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")

plt.show()