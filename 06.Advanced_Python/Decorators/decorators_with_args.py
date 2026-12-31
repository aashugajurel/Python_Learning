def my_deco(func):

    def wrapper(name):
        print("Starting")

        func(name)

        print("Ccompleted")


    return wrapper


@my_deco
def greet(name):
    print("Hello",name)


greet("Ram")