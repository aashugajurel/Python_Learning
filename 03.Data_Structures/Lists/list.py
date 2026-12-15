numbers = [10,20,30,40,50]

names = ["Ram","Shyam","Hari"]

mixed = [10,"Python",20.5,True]

empty = []

#Accessing
print(numbers[0])
print(numbers[-1])

#Slicing
print(numbers[1:4])
print(numbers[::-1])

#Update
numbers[1] = 200
#Add
numbers.append(60)

#Removing
numbers.remove(30)

# Checking members
print(50 in numbers)

#Length
print(len(numbers))

print(numbers)

