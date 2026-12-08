class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary


    @property
    def salary(self):
        return self.__salary


    @salary.setter
    def salary(self,sal):
        self.__salary=sal

    def display(self):
        print("name of EMployee:",self.name)
        print("the salary of Employee is:",self.__salary)



c1=Employee("shreya",1800000)
c1.display()

c1.salary=15000
c1.display()