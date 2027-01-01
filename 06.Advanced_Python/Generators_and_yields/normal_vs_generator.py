#Normal

def nums():
    return [1,2,3,4,5]

print(nums())

#Generator

def numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

for num in numbers():
    print(num)