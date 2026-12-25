#Class method :A class method works with class-level data and receives cls as its first parameter.
# It uses the @classmethod decorator.


# Static method : A static method is a method that does not require automatic access to instance or class data.
# It uses the @staticmethod decorator.

class Std:
    college = "ASMT"

    def __init__(self,name):
        self.name = name

    @classmethod
    def change_college(cls,new_college):
        cls.college = new_college

    @staticmethod
    def welcome():
        print("Welcome to Student Mnt System ")

std1 = Std("Ram")
print(std1.college)
Std.change_college("Amrit")
print(std1.college)
Std.welcome()