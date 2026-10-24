#linear q using linked list
#removing element from front is deque
#adding at rear is enque

class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class  Q:
    def __init__(self):
        self.rear=None
        self.front=None

    def enque(self,newnode):
        # if self.rear:
        #     self.rear.next=newnode
        #     self.rear=newnode
        # else:
        #     self.front=self.rear=newnode

        if self.front==None:
            self.front=self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode


    def print(self):
        if self.front==None:
            print("empty")
        else:
           temp=self.front
           while temp:
               print(temp.data)
               temp=temp.next

    def dequeue(self):
        if self.front:
            temp=self.front
            self.front=self.front.next
            if self.front==None:
               self.rear=None 
               print("now queue is empty")  
            temp=None

q=Q()
print("enque the elements in q")
q.enque(Node(10))
q.enque(Node(20))
q.enque(Node(30))   
q.print()
print()

print("deque element from front")
q.dequeue()
q.dequeue()
q.dequeue()
q.print()