def outer():

    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    inner()

    print(count)

outer()