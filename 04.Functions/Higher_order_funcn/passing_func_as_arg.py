def sq(n):
    return n*n

def cube(n):
    return n*n*n

def calc(func,value):
    return func(value)

print (calc(sq,5))
print (calc(cube,5))
