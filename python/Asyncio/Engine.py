class Engine:
    def __init__(self,type,horsepower):
        self.type=type
        self.horsepower=horsepower


    def display(self):
        print("tyoe of engine is:",self.type)
        print("horsepower is:",self.horsepower)
class Car:
    def __init__(self,carname,type,horsepower):
        self.carname=carname
        self.type=type
        self.horsepower=horsepower

    def displaycar(self):
        self.engine=Engine(self.type,self.horsepower)
        print("Car name is:",self.carname)
        self.engine.display()

c1=Car("porshe","abc",124)
c1.displaycar()
