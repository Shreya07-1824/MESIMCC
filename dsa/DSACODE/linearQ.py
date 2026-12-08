class Node:
    def __init__(self,value):
        self.data=value
        self.next=None


class Q:
    def __init__(self):
        self.front=None
        self.rear=None

    def enqueue(self,newnode):
        if self.front==None:
            self.front=self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode

    def dequeue(self):
        temp=self.front
        self.front=self.front.next
        temp=None

    def display(self):
        if self.front==None:
            print("queue is Empty")
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next
        print()

q=Q()
q.enqueue(Node(10))
q.enqueue(Node(20))
q.enqueue(Node(30))
q.enqueue(Node(40))

q.display()

for i in range(3):
    q.dequeue()


q.display()

