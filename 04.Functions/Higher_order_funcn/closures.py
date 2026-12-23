#closure occurs when an inner function remembers variables from its enclosing function even after
#  the outer function has finished executing.
def multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double = multiplier(2)
triple = multiplier(3)

print("Double :",double(5))
print("Triple :",triple(5))