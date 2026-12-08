class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class DQ:
    def __init__(self):
        self.front=self.rear=None

    def enqueue(self,newnode,ch):
        if self.rear==None:
            self.front=self.rear=newnode
            return
        else:
            if ch=='r':
                self.rear.next=newnode
                self.rear=newnode
            else:
                newnode.next=self.front
                self.front=newnode

    def dequeue(self,ch):
        if self.rear:
            temp=self.front
            if self.rear==self.front:
                print("node removed:",self.front.data)
                self.rear=self.front=None
                print("que is empty")
                del temp
                return
            
            if ch=='f':
                print("Node removed:",self.front.data)
                self.front=self.front.next
            else:
                while temp.next!=self.rear:
                    temp=temp.next

                print("node removed",temp.next.data)
                temp.next=self.rear.next
                self.rear=temp
            del temp


        else:
            print("queue empty")


    def display(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()


d=DQ()
d.enqueue(Node(10),'r')
d.enqueue(Node(20),'f')
d.enqueue(Node(30),'r')
d.enqueue(Node(40),'f')

d.display()
d.dequeue('r')

d.display()
