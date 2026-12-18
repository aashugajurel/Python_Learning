import copy
orignal = [[1,2],[3,4]]

deep = copy.deepcopy(orignal)

orignal[0][0] = 100

print(orignal)
print(deep)

