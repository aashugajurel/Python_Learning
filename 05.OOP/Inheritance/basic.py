# Inheritance is an OOP feature that allows one class to acquire the properties and methods of another class.



class Animal:

    def eat(self):
        print("Animal eats food")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


dog = Dog()

dog.eat()
dog.bark()