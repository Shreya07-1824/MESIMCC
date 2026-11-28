class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class Stack:
    def __init__(self):
        self.top=None


    def isEmpty(self):
        return self.top==None

    def push(self,newnode):
            
            newnode.next=self.top
            self.top=newnode


    def pop(self):
        if self.isEmpty==None:
              print("stack is empty")

        else:
            temp=self.top
            print("popped item is:",temp.data)
            self.top=self.top.next
            temp=None

    def display(self):
         temp=self.top
         while temp:
              print(temp.data)
              temp=temp.next

    def rev(self):
        temp=self.top
        while temp:
            s1.push(Node(temp.data))
            temp=temp.next



        


s=Stack()
s1=Stack()
s.push(Node(10) )
s.push(Node(20) )
s.push(Node(30) )   
s.push(Node(40) )
s.push(Node(50) )
s.display()
print() 
s.rev()
s1.display()


s.pop()