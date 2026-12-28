# Combination of two or more types of inheritance.

class A:
    def show(self):
        print("class A")

class B:
    pass

class C(A):
    pass

class D(B,C):
    pass

obj = D()
obj.show()

print(D.mro()) #Method Resolution Order
