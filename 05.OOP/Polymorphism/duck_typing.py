# Python focuses on what an object can do rather than its specific class.


class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())


# Both objects work because they provide the sound() method.