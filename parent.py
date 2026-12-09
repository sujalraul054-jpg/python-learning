class parent:
    def display(self):
        print("i am a person")
class Student(parent):
    def study(self):
        print("i am a studying person")

s1 = Student()
s1.display()
s1.study()
