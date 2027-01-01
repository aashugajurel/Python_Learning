def repeat(times):
    def decorator(funcn):

        def wrapper():
            for i in range(times):
                funcn()

        return wrapper

    return decorator

@repeat(3)

def greet():
    print("hello")

greet()






