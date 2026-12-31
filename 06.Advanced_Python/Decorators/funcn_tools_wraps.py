from functools import wraps

def my_decorator(func):

    @wraps(func)
    def wrapper(*args,**kwargs):
        print("Executing funcn")
        return func(*args,**kwargs)

    return wrapper

@my_decorator
def greet():

    print("hello")

greet()

print(greet.__name__)
print(greet.__doc__)