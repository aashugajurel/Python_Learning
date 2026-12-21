def calc(a,b):
    total = a+b
    diff = a - b
    prod = a * b

    return total,diff, prod

result = calc(20,67)

print(result)

# py packs these returned values in tuples
#
# OR
def calculate(a,b):
    return a+b,a-b,a*b

total1,diffe ,product = calculate(20,10)

print(total1)
print(diffe)
print(product)