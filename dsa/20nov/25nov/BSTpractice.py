class Node:
    def __init__(self,value):
        self.right=None
        self.data=value
        self.left=None

class BST:
    count=0
    def __init__(self):
        self.root=None


    def insert(self,newnode):
        if self.root is None:
            self.root=newnode

        else:
            temp=self.root
            while True:
                if newnode.data<temp.data:
                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left

                else:
                    if temp.right is None:
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)


    def preorder(self,rt):
            if rt is None:
                return
            else:
                print(rt.data,end=" ")
                self.preorder(rt.left)
                self.preorder(rt.right)

    def postorder(self,rt):
                if rt is None:
                    return
                else:
                    self.postorder(rt.left)
                    self.postorder(rt.right)
                    print(rt.data,end=" ")


    def findminmax(self,rt):
        temp=rt
        while temp.left is not None:
              temp=temp.left
        print("\nminimum is:",temp.data)

        temp=rt
        while temp.right is not None:
                temp=temp.right
        print("\nmaximum is:",temp.data)


    def leaf_node(self,rt):
        if rt is None:
              return rt
        else:
            self.leaf_node(rt.left)
            if rt.left is not None or rt.right is not  None:
                self.count+=1

            print(rt.data,end=" ")
            self.leaf_node(rt.right)


    def count_node(self,rt):
        if rt is None:
                return rt
        else:
                self.count_node(rt.left)
            
                self.count+=1
         
                
                self.count_node(rt.right)


    def del_node(self,rt,value):
        if rt is None:
              return rt

        
        if value<rt.data:
            rt.left=self.del_node(rt.left,value)
        elif value>rt.data:
            rt.right=self.del_node(rt.right,value)

        else:
                if rt.left is None:
                    return rt.right

                if rt.right is None:
                     return rt.left

                succ=self.get_successor(rt)
                rt.data=succ.data
                rt.right=self.del_node(rt.right,succ.data)


        return rt


    def get_successor(self,temp):
        temp=temp.right
        while temp is None and temp.left is not None:
            temp=temp.left
        return temp


    def search(self,val):
        temp=self.root
        while temp:
            if val==temp.data:
                print("value is present",temp.data)
                return

            elif val<temp.data:
                 temp=temp.left

            else:
                temp=temp.right
        print("value not found")
            

               
                     




         

        
              




b1=BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))

print("/n inOrder is:")
b1.inorder(b1.root)

b1.count=0
b1.leaf_node(b1.root)
print("\nthe total leaf nodes are:",b1.count)

b1.count=0
b1.count_node(b1.root)
print("\nthe total nodes are:",b1.count)

b1.count=0
b1.count_node(b1.root.left)
print("\nthe total nodes in left subtree are:",b1.count)

b1.count=0
b1.count_node(b1.root.right)
print("\nthe total nodes in right subtree are:",b1.count)


print("\n preorder is:")
b1.preorder(b1.root)

print("\n postorder is:")
b1.postorder(b1.root)


b1.findminmax(b1.root)
print()

b1.del_node(b1.root,450)

print("/n inOrder is:")
b1.inorder(b1.root)

b1.search(10)












