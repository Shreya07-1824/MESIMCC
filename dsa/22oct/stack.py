#stack using linked list
class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isEmpty(self):
        return self.top is None

    def push(self,newnode):
        newnode.next=self.top
        self.top=newnode


    def print(self):
        temp=self.top
        print("")
        while(temp):
            print(temp.data)
            temp=temp.next


    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
           temp=self.top
           print("popped element:",temp.data)
           self.top=self.top.next
           temp=None

    def reverse(self):
        temp=self.top
        while temp:
            s1.push(Node(temp.data))
            temp=temp.next 

    #peek element
    def peek(self):
        print("top element is:",self.top.data)
    #size of stack
    def size(self):
        count=0
        temp=self.top
        while temp:
            count+=1
            temp=temp.next
        print("total size is:",count)

    def getMax(self):
        temp=self.top
        max=temp.data
        while temp:
            if temp.data>max:
                max=temp.data
            temp=temp.next
        print("the max element from stack is:",max)

    def getMin(self):
            temp=self.top
            min=temp.data
            while temp:
                if temp.data<min:
                    min=temp.data
                temp=temp.next
            print("the min element from stack is:",min)

#que write a function to reverse stack using another stack


s=Stack()
s1=Stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.print() 
print()

# s.pop()
# s.pop()
# s.pop()
# s.pop()
s.reverse()
s1.print()

s.peek()
s.size()
s1.getMax()
s1.getMin()






          
    

    