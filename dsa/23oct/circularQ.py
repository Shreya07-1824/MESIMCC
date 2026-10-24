class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class  CQ:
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

        self.rear.next=self.front


    def print(self):
        if self.front==None:
            print("empty")
        else:
           temp=self.front
           while temp:#or we can use here True
               print(temp.data)
               temp=temp.next
               if temp==self.front:
                   break

    def dequeue(self):
        if self.front: #atleast one node in queue
            temp=self.front
            
            
            if self.front==self.rear:#updated for circulat when only one node in queue
               self.rear=self.front=None 
            #    print("now queue is empty")  optional cause already written in print()
               
            else:
               self.front=self.front.next
               self.rear.next=self.front
            temp=None

cq=CQ()
cq.enque(Node(10))
cq.enque(Node(20))
cq.enque(Node(30))
cq.print()

print()
cq.dequeue()
cq.dequeue()
cq.dequeue()

cq.print()