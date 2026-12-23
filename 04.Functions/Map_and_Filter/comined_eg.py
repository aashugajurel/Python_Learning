numbs = [1,2,3,5,7,8,9,56,76]

even = filter(lambda x : x%2 == 0,numbs)

squares = map(lambda x:x ** 2,even)

print(list(squares))