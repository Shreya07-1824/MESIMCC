class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class cirQ:
    def __init__(self):
        self.front=None
        self.rear=None

    def enqueue(self,newnode):
        if self.front==None:
            self.front=self.rear=newnode

        else:
            self.rear.next=newnode
            self.rear=newnode
        self.rear.next=self.front

    def display(self):
        if self.front==None:
            print("que is empty")
        else:
            temp=self.front
            while temp:
                print(temp.data)
                temp=temp.next
                if temp==self.front:
                    break
            print()

    def dequeue(self):
        if self.front:
            temp=self.front

            if self.front==self.rear:
                self.front=self.rear=None
            else:
                self.front=self.front.next
                self.rear.next=self.front
            temp=None

            
c1=cirQ()
c1.enqueue(Node(10))
c1.enqueue(Node(20))
c1.enqueue(Node(30))
c1.enqueue(Node(40))
c1.display()

c1.dequeue()
c1.display()

