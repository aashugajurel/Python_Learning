# A decorator is a function that modifies or extends another function's behavior without changing its original code.
# widely used in Django.

def my_decorator(func):

    def wrapper():
        print("B4 function")

        func()

        print("After funcn")

    return wrapper

@my_decorator

def greet():
    print("Hello Python")

greet()
