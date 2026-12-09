import matplotlib.pyplot as plt

names = ["Rahul", "Amit", "Priya", "Neha", "Karan"]
marks = [85, 72, 95, 68, 89]
plt.pie(marks,labels=names, autopct="%1.1f%%")

plt.title("Student Performance")
plt.show()
