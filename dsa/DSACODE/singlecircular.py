class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class SSL:
    def __init__(self):
        self.head=None


    def append(self,newnode):
        if self.head==None:
            self.head=newnode

        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next

            temp.next=newnode
        newnode.next=self.head

    def insert(self,newnode,pos):
        if pos==1:
            temp=self.head
            while(temp.next!=self.head):
                temp=temp.next
            newnode.next=self.head
            self.head=newnode
            temp.next=self.head

        else:
            p=1
            temp=self.head
            while(p!=pos-1  and temp.next!=self.head):
                temp=temp.next
                p+=1

            newnode.next=temp.next
            temp.next=newnode

    def delete(self,value):
        temp=self.head
        if temp.data==value:
            while temp.next!=self.head:
                temp=temp.next

            self.head=self.head.next
            temp.next=self.head

        else:

            while(temp.data!=value):
                prev=temp
                temp=temp.next
                if temp==self.head:
                    print("value not present in list")
                    return

            prev.next=temp.next
            temp=None

    def print(self):
        if self.head==None:
            print("List is Empty")

        temp=self.head
        while True:
            print(temp.data,end=" ")
            temp=temp.next
            if temp==self.head:
                break


l1=SSL()

l1.append(Node(10))
l1.append(Node(20))
l1.append(Node(30))
l1.append(Node(40))
l1.append(Node(50))

l1.print()
l1.insert(Node(60),2)

l1.delete(60)
l1.print()





            