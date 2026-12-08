import threading
import time
class Product:
    def  __init__(self,product_id,product_name,price):
        self.product_id=product_id
        self.product_name=product_name
        self.price=price


    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self,value):

            if value<=0:
                raise ValueError("price must not be negative or zero")
            self.__price=value

        
           
        
        # else:
        #     self.__price=value1
        

    def display(self):
        print("id:",self.product_id)
        print("name:",self.product_name)
        print("price",self.__price)


    def calculate_discount(self):
        if self.__price>5000:
            print("discount price is:",(self.price*20)/100)
            print("final price",(self.__price)-(self.price*20)/100)

        elif self.__price>=2000 and self.__price<=4999:
            print("discount price is:",(self.price*10)/100)
            print("final price",(self.__price)-(self.price*10)/100)
        
        else:
            print("discount price is:",(self.price*5)/100)
            print("final price",(self.__price)-(self.price*5)/100)


    def generate_reports(self):
        print("Inventory report generation started")
        time.sleep(3)
        print("Inventory report generated successfully")
 
class Store:
    def __init__(self):
        self.product=[]


    def add_product(self,product):
        self.product.append(product)

    def display_product(self):
        for product in self.product:
            product.display()
            product.calculate_discount()
            print()



s1=Store()
for i in range(4):
    try:
        id=int(input("Enter id"))
    
        name=input("enter the product name")
        price=int(input("enter the price"))
    
        p1=Product(id,name,price)
        s1.add_product(p1)
    except ValueError as e :
        print(e)

    
    

s1.display_product()

t1=threading.Thread(target=p1.generate_reports)
t1.start()
t1.join()
