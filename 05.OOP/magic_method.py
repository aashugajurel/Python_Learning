# Magic methods are special methods with double underscores before and after their names.

class Std:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):

        return f"{self.name} is {self.age} years old"

    def __len__(self):
        return self.age

student = Std("Aasish",20)

print(student)
print(len(student))