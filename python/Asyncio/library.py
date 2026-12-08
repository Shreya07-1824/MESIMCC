
import datetime
import asyncio
class InvalidBookPrice(Exception):
    pass

class Book:
    def __init__(self,book_id,book_name,author,price):
        self.book_id=book_id
        self.book_name=book_name
        self.author=author
        self.price=price
        self.today=datetime.date.today()
        self.duedate=self.today+datetime.timedelta(days=14)



    @property
    def price(self):
         return self.__price


    @price.setter
    def price(self,price):
        if price<=0:
            raise InvalidBookPrice("price Invalid") 
        self.__price=price
        

    def display_details(self):
        print("book id:",self.book_id)
        print("book name:",self.book_name)
        print("author:",self.author)
        print("price:",self.price)
        print("borrowdate:",self.today.strftime("%d-%m-%Y"))
        print("duedate:",self.duedate.strftime("%d-%m-%Y"))
        self.calculate_late_fee()

        print()


    def calculate_late_fee(self):
        charge=0
        days=(self.duedate-self.today).days
        if days<=5:
            charge=5
        elif days<=10:
            charge=10

        else:
            charge=20

        totalcharge=days*charge
        print("total charge is:",totalcharge)   



async def generate_book_report():
    print("Book report generation started")
    await asyncio.sleep(3)
    print("Book report generation completed")


async def generate_fine_report():
    print("Fine report generation started")
    await asyncio.sleep(2)
    print("Fine report generation completed")


async def main():

    # task1 = asyncio.create_task(generate_book_report())
    # task2 = asyncio.create_task(generate_fine_report())

    await asyncio.gather(generate_book_report(), generate_fine_report())

    print("All reports generated successfully")




            
class Ebook(Book):
    def __init__(self,book_id,book_name,author,price,file_size):
        super().__init__(book_id,book_name,author,price)
        self.file_size=file_size


    def display_details(self):
        super().display_details()
        print("filesize is:",self.file_size)



    def __eq__(self,other):
           return self.price==other.price

class Library:
    def __init__(self):
        
        self.book=[]

    def add_book(self,book):
        self.book.append(book)

    def display_books(self):
        for book in self.book:
            book.display_details()
            print()








# id=int(input("enter id"))
# name=input("enter book name")
# author=input("enter book author name")
# price=int(input("enter price"))
# b1=Book(id,name,author,price)
# b1.price=2001
# b1.display_details()
# b1.calculate_late_fee(3)

l1=Library()
for i in range(2):
    try:

        id=int(input("enter id"))
        name=input("enter book name")
        author=input("enter book author name")
        price=int(input("enter price"))
        b1=Book(id,name,author,price)
        l1.add_book(b1) 
    
    except InvalidBookPrice as e:
        print(e)  


l1.display_books()


e1=Ebook(1,"shjd","absg",400,20)
e2=Ebook(2,"shdhd","sjdh",400,20)
e1.display_details()
print(e1==e2)

asyncio.run(main())








 



