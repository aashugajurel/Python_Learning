#Creating Tuples
numbers = (10,20,30,40)

names = ("Ram","Shyam", "Hari")

#Accessing
print(numbers[0])
print(numbers[-1])

#slicing
print(numbers[1:3])

#Single tuple element
single = (10,)

#packing
student = ("Ram",20,"CSIT")

#unpacking
name,age,course = student

print(name)
print(age)
print(course)


# Tuples use ().
# Tuples cannot be modified after creation.
# They allow duplicate values.
# A single-element tuple requires a comma.
# They support indexing and slicing.