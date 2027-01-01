nums = (x*x for x in range(1,6))

print(next(nums))
print(next(nums))
print(next(nums))

'''
Why use generators?
- Saves memory.
- Produces values when needed.
- Useful for large datasets.
- Useful for processing large files and data streams.
'''