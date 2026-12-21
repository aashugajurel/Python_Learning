def fibo(n):
    if n <= 1:
        return n

    return fibo(n-1) + fibo(n-2)

inp = int(input("Enter number to calculate fibonacci series "))
for i in range(inp):
    print(fibo(i),end=" ")