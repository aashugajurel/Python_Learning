A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Union
print(A.union(B))
print(A | B)

# Intersection
print(A.intersection(B))
print(A & B)

# Difference
print(A.difference(B))
print(A - B)

# Symmetric difference
print(A.symmetric_difference(B))
print(A ^ B)

# Subset
print({1, 2}.issubset(A))

# Superset
print(A.issuperset({1, 2}))

# Disjoint
print(A.isdisjoint({7, 8}))