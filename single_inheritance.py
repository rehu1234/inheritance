#one child class inherits only one parent class
class Parent: 
    def __init__(self):
        print("Parent class constructor")
    def parent_method(self):
        print("Parent class method...")
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child class constructor")
    def child_method(self):
        print("Child class method...")
    def parent_method(self):
        print("Child class parent method...")
        super().parent_method()
child=Child()
child.child_method()
child.parent_method()