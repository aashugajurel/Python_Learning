# Abstraction is the process of hiding implementation details and showing only essential features to the user.

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):

    def __init__(self,l,b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

rectangle = Rectangle(10,60)
print(rectangle.area())