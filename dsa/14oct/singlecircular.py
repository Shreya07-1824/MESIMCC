#single circular list
class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class SLL:
    def __init__(self):
        self.head=None


    def append(self,new_node):
        if(self.head==None):
            self.head=new_node
            
            
        else:
            temp=self.head
            while(temp.next!=self.head):
                temp=temp.next
            temp.next=new_node
        new_node.next=self.head

        
    def print(self):
        temp=self.head
        while(True):
            print(temp.data)
            temp=temp.next
            if temp==self.head:
                break

        

    def insert(self,new_node,pos):
        if(pos==1):  #insert node at 1st position
            temp=self.head
            while(temp.next!=self.head):#find the last node
                temp=temp.next
            new_node.next=self.head
            self.head=new_node
            temp.next=self.head
        else:#insert node from second to last
            p=1     
            temp=self.head
            while(p!=pos-1 and temp.next!=self.head):
                temp=temp.next
                p+=1
    


            new_node.next=temp.next
            temp.next=new_node

    def delete(self,nodevalue):
        
        temp=self.head
        prev=None
        if(temp.data==nodevalue):#first node to delete
            #self.head=self.head.next
            while temp.next!=self.head:#find last node
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head
        else:
            while(temp.data!=nodevalue):
                prev=temp
                temp=temp.next
                if temp==self.head:
                   print("value not present in the list")
                   return
            


            prev.next=temp.next
            temp=None

    

                



list1=SLL()
n1=Node(10)
n2=Node(20)
list1.append(n1)
list1.append(n2)
list1.append(Node(30))
list1.append(Node(40))
list1.print()

list1.insert(Node(34),1)
print()
list1.print()


list1.insert(Node(42),70)
print()
list1.print()





list1.delete(34)
print()
list1.print()

# list1.delete(67)
# print()
# list1.print()



