class Node:
    def __init__(self,value,pr):
        self.data=value
        self.priority=pr
        self.next=None

class PriorityQueue:
    def __init__(self):
        self.front=self.rear=None


    def enqueue(self,newnode):
        if self.front==None:
            self.front=newnode
            return

        if newnode.priority<self.front.priority:
            newnode.next=self.front
            self.front=newnode
            return

        else:
            temp=self.front
            while temp.next:
                if newnode.priority<temp.priority:
                    break
                else:

                    temp=temp.next
            newnode.next=temp.next
            temp.next=newnode


    def dequeue(self):
        temp=self.front
        self.front=self.front.next
        temp=None

    def display(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next
        print()

p=PriorityQueue()
p.enqueue(Node(10,3))
p.enqueue(Node(20,2))
p.enqueue(Node(30,1))

p.display()
p.dequeue()
p.display()


                
