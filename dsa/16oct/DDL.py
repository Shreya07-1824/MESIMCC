class Node:
    def __init__(self,value):
        self.data=value
        self.next=None
        self.prev=None

class DDL:
    def __init__(self):
        self.head=None


    def append(self,new_node):
        if(self.head==None):
            self.head=new_node
        

        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
            new_node.prev=temp

    def print(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next

    def insert(self,new_node,pos):
        if(pos==1): #insert at first position
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node

        else:#insert from 2 nd to last position
            p=1
            
            temp=self.head
            while(p!=pos-1 and temp.next):
                temp=temp.next
                p+=1
            if temp.next: # when we want to insert at last position thats why this condition
              temp.next.prev=new_node #it should use before updating
            new_node.prev=temp
            new_node.next=temp.next
            temp.next=new_node


    # def delete(self,value):
    #     temp=self.head
    #     if(temp.data==value):
    #             self.head=self.head.next
    #     else:
    #         while(temp.data!=value):
    #             prev=temp
    #             temp=temp.next
    #             if temp==None:
    #                 print("value not present in the list")
    #                 return

    #         prev.next=temp.next
    #         temp=None



    



list1=DDL()
n1=Node(10)
n2=Node(20)
print("appended the node")
list1.append(n1)
list1.append(n2)
list1.print()
print()

list1.insert(Node(30),3)
list1.print()
print()

