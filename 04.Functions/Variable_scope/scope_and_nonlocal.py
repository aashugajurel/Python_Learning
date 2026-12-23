def outer():
    msq = "hello"

    def inner():
        print(msq)

    inner()

outer()
