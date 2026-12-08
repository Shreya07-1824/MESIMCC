class Node:
    def __init__(self,roll,name,marks):
        self.roll=roll
        self.name=name
        self.marks=marks
        self.next=None


class LL:
    def __init__(self):
        self.head=None


    def add(self,newnode):
        if self.head==None:
            self.head=newnode

        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=newnode

    def display(self):
        temp=self.head
        while temp:
            print(temp.roll,temp.name,temp.marks)
            temp=temp.next
        print()

    def search(self,roll):
        temp=self.head
        while temp:
            if temp.roll==roll:
                print("roll found :",temp.roll,temp.name,temp.marks)
                return
            temp=temp.next
        print("not found")


    def update(self,roll,mark):
        temp=self.head
        while temp:
            if temp.roll==roll:
                temp.marks=mark
                return
            temp=temp.next
        print("not in list")

    def highmark(self):
        temp=self.head
        highest=temp
        while temp:
            if temp.marks>highest.marks:
                highest=temp
                return
            temp=temp.next

        print("highest marks is:",highest.marks)


    def less(self):
            temp=self.head
            while temp:
                if temp.marks<40:
                    print(temp.marks)
                    return
                temp=temp.next

            print("no student with less 40")
    

          

l1=LL()
l1.add(Node(1,'shreya',100))
l1.add(Node(2,'sakshi',90))
l1.add(Node(3,'asha',80))

l1.display()
l1.search(2)
l1.update(2,95)
l1.display()

l1.highmark()
l1.less()