numbers = [1,2,3,4,5,8]

result = [
    "Even" if num % 2 == 0 else "ODD"
    for num in numbers
]
print(result)