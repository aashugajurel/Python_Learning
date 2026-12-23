# map() applies a function to every item in an iterable and returns a map iterator.

# Syntax : map(function,iterable)

#Square of every number

num = [1,2,3,4,5]

def square(n):
    return n ** 2

result = map(square,num)
print(list(result))