def outer():

    def inner():
        print("Inner funcn executed ")

    return inner

res = outer()

res()