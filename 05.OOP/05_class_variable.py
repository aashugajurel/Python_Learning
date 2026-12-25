class Student:
    college = "ASMT"

    def __init__(self,name):
        self.name = name

std1 = Student("Ramuu")
std2 = Student("Shyamu")

print(std1.name)
print(std2.name)

print(std1.college)
print(std2.college)


'''
Instance variable
A variable that belongs to a particular object'''

'''
Class variable
A variable shared by all objects of a class.'''