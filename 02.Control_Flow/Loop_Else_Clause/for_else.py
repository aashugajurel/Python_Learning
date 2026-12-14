for i in range(1,6):
    print(i)

else:
    print("Loop completed")

print()
# when break is used

for i in range(1,6):

    if i == 3 :
        break

    print(i)

else:
    print("Loop Completed")

print()

#Example --- Searching a number

numbers = [10,20,30,40,50]
target = 60

for num in numbers:

    if num == target:
        print("Number found")
        break

else:
     print("Number not found")