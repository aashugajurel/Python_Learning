numbers = [40,10,30,20,10]

#append
numbers.append(50)
print(numbers)

#extend
numbers.extend([60,70])
print(numbers)

#insert
numbers.insert(1,15)
print(numbers)

#remove
numbers.remove(10)
print(numbers)


#pop
removed = numbers.pop()
print("Removed : ",removed)

#index
print(numbers.index(30))


#count
print(numbers.count(10))

#sort
numbers.sort()
print(numbers)

#copy
new_numbers = numbers.copy()

#clear
new_numbers.clear()
print(new_numbers)

