#morethan one child class inherits only one parent classs
#son,daughter-->parent
#parent -->gold and land
#daughter -->gold,son -->land
#own properties daughter -->house,son -->Car
class Parent:
    def __init__(self):
        pass
    def son_properties(self):
        print("Son --land property")
    def daughter_properties(self):
        print("Daughter --Gold")
class son(Parent):
    def __init__(self):
        pass
    def son_properties(self):
        super().son_properties()
        print("Son own property -Car")
class Daughter(Parent):
    def __init__(self):
        pass
    def daughter_properties(self):
        print("Daughter own property - House")
        super().daughter_properties()
son=son()
son.son_properties()
Daughter=Daughter()
Daughter.daughter_properties()