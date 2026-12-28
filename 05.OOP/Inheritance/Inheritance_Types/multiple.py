# One child inherits from multiple parent classes.

class Father:
    def father_skill(self):
        print("Driving")

class Mother:
    def mother_skill(self):
        print("Cooking")

class Child(Father,Mother):
    pass

obj = Child()

obj.father_skill()
obj.mother_skill()
