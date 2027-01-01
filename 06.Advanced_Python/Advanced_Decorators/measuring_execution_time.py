import time
from functools import wraps

def calculate_time(func):

    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter()

        res = func(*args,**kwargs)
        end = time.perf_counter()

        print("Execution time:",end - start)

        return res

    return wrapper

@calculate_time
def calculate_time():
    total = sum(range(10000))
    return total

print(calculate_time)