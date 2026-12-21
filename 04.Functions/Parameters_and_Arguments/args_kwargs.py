def add_numbers(*args):
    total = 0

    for num in args :
        total += num

        print("Total : ",total)

add_numbers(10,20)
add_numbers(10,20,30)
add_numbers(1,2,3,4,5)




def show(*args):
    print(args)
    print(type(args))

show(10,20,30)