#Creating sets
numbers = {10,20,30,40}
print(numbers)
#Duplicate values automatically removed
values = {10,20,20,30,30}

print(values)

#Empty set
empty = set()

#Adding
numbers.add(50)

#add multiple values
numbers.update([60,70,80])

#removing
numbers.remove(20)

#safe removal
numbers.discard(100)

#remove arbitary element
numbers.pop()
print(numbers)

#length
print(len(numbers))

#membership
print(30 in numbers)