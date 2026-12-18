import copy

orignal = [[1,2],[3,4]]

shallow = copy.copy(orignal)
orignal[0][0] = 100

print(orignal)
print(shallow)
