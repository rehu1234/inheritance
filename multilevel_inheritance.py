#one child class inherits from itself inherited class 
class A:
    def __init__(self):
        print("This is A class constructor")
    def a_method(self):
        print("A class instance method...")
class B(A):
    def __init__(self):
        super().__init__()
        print("This is B class constructor")
    def b_method(self):
        print("B class instance method...")
class C(B):
    def __init__(self):
        #super().__init__()
        print("C class instance constructor")
    def c_method(self):
        print("C class instance method...")
c=C()
c.a_method()
c.b_method()
c.c_method()