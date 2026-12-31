# A decorator should support different numbers of arguments.

def my_deco(func):

    def wrapper(*args,**kwargs):

        print("Funcn Started")

        res = func(*args,**kwargs)

        print("Funcn Completed")

        return res
    return wrapper

@my_deco
def add(a,b):
    return a + b

print(add(10,500))