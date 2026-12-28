# A class inherits from a child class, forming a chain.

class Grandfather:
    def house(self):
        print("Grandfather's house")

class father(Grandfather):
    pass

class Child(father):
    pass

obj = Child()
obj.house()
