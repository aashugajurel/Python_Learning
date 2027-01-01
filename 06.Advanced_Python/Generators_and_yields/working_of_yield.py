def generate():
    print("First execution")
    yield 1

    print("Sec exec....")
    yield 2
    
    print("Third exec....")
    yield 3

res = generate()

print(next(res))
print(next(res))
print(next(res))

# Each time next() is called, the generator resumes from where it previously paused.