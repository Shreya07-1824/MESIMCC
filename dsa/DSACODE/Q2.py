class Node:
    def __init__(self,id,name):
        self.id=id
        self.name=name


class Q2:
    def __init__(self):
        self.front=self.rear=None


    def enqueue(self,newnode):
        if self.front==None:
            self.front=self.rear=newnode

        else:
            self.rear.next=newnode
            self.rear=newnode

    def nextcust(self):
        if self.front:
            print(self.front.name)

        print("queue is emty")

    def dequeue(self):
        if self.front:
            temp=self.front
            self.front=self.front.next

            temp=None

    def search(self,id):
        temp=self.front

        while temp:
            if temp.id==id:
                print("found")
                return
        print("not found")

