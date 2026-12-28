# Polymorphism means one interface or method name can have different behaviors depending on the object.

class Dog:

    def sound(self):
        print("Bark")

class Cat:

    def sound(self):
        print("Meow")

animals = [Dog(),Cat()]

for animal in animals:
    animal.sound()
    