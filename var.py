class Instance_Class_Variables:
    Class_Variables="I'm class varaible"
    def __init__(self):
        pass
    def instance_variable(self,var01,var02):
        self.var01=var01 #instance variable
        self.var02=var02 #instance variable
    def printing_varaible(self):
        print(f"Instance Variable01:{self.var01}")
        print(f"Instance Variable02:{self.var02}")
        print(f"Class variable:{self.Class_Variables}")
        icv = Instance_Class_Variables()
        icv.instance_variable("Instance value01","Instance value02")
        icv.printing_varaible()
