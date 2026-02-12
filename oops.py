class Sample:
    #default constructor
    def __init__(self):
        print("I'm constructor calling")
    #parameterized constructor
    def __init__(self,name):
        print("I'm parameterized constructor")
        print(f"name:{name}")
    def __init__(self,name=None):
        if name is None:
         print("I'm default constructor")
        else:
         print("I'm parameterized constructor")
         print(f"Name:{name}")
    #without arguments methods
    def sample_method(self):
        print("This is sample method")
    #with arguments methods
    def sample_method2(self,city):
        print(f"city:{city}")
    obj1= Sample()
    obj2= Sample("a")

    obj1.Sample_method()
    obj2.Sample_method2("vja")

    obj1.Sample_method()
    obj2.Sample_method2("rehu")