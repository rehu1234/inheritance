#one child class inherits morethan one parent class
class A:
    def a_method(self):
        print("A class method...")
class B:
    def b_method(self):
        print("B class method...")
class C (A,B):
    def c_method(self):
        print("C class method...")
c = C()
c.a_method()
c.b_method()
c.c_method() 
