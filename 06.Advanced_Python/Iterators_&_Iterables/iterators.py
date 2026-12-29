nums = [10,30,20,50]

iterator = iter(nums)

print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))

#IF elements are finished
numbers = [10, 20]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))   #StopIterator will comes
