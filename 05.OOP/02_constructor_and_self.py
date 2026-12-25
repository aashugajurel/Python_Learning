#A constructor is a special method that is automatically called when an object is created.
#Constructor Method : __init__()

class Student:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("Name : ",self.name)
        print("Age : ",self.age)

std1 = Student("Ram",20)
std2 = Student("Shyam",22)

std1.display()
std2.display()

#self refers to the current object of a class.
#self is not a reserved keyword, but it is the standard convention in Python.
