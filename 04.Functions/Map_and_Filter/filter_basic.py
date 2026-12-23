#filter() selects elements from an iterable for which a given function returns True.

#syntax : filter(function,iterable)

nums = [1,2,4,3,5,7,6,55,89]
result = filter(lambda x:x%2 == 0,nums)

print(list(result))
