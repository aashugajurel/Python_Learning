'''- __enter__() — Executes when entering the with block.
- __exit__() — Executes when leaving the with block.
'''


class MyContext:

    def __enter__(self):
        print("Entering Context")
        return self

    def __exit__(self,exc_type,exc_value,traceback):
        print("Existing Context")


with MyContext():
    print("Inside with block")