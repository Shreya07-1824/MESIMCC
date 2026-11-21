
class node:
    def __init__(self,pid,name,pr):
        self.pid=pid
        self.name=name
        self.priority=pr
        self.next=None


class PriorityQueue:
    def __init__(self):
        self.front=None

    # Add Process
    def enqueue(self,new_node):
        if self.front==None:
            self.front=new_node
            return

        if self.front.priority>new_node.priority:
            new_node.next=self.front
            self.front=new_node
            return

        temp=self.front

        while temp.next:
            if new_node.priority<temp.next.priority:
                break
            else:
                temp=temp.next

        new_node.next=temp.next
        temp.next=new_node

    # Execute Process
    def dequeue(self):
        if self.front:
            temp=self.front
            print("Executed Process:")
            print("Process ID:",temp.pid)
            print("Process Name:",temp.name)
            print("Priority:",temp.priority)
            self.front=self.front.next
        else:
            print("No process to execute")

    # View Next Process
    def display_next(self):
        if self.front:
            print("Next Process to be executed:")
            print("Process ID:",self.front.pid)
            print("Process Name:",self.front.name)
            print("Priority:",self.front.priority)
        else:
            print("No process available")

    # Display All Processes
    def display_all(self):
        if self.front==None:
            print("No pending processes")
            return

        temp=self.front
        print("Pending Processes:")

        while temp:
            print("Process ID:",temp.pid,
                  "Name:",temp.name,
                  "Priority:",temp.priority)
            temp=temp.next

    # Count Processes
    def count(self):
        temp=self.front
        c=0

        while temp:
            c=c+1
            temp=temp.next

        print("Total pending processes:",c)


# Create Priority Queue
pq=PriorityQueue()


# Add Processes
pq.enqueue(node(101,"Chrome",3))
pq.enqueue(node(102,"System",1))
pq.enqueue(node(103,"Music",4))
pq.enqueue(node(104,"Browser",2))

# Execute Process
print("\nExecuting Process:")
pq.dequeue()

# View Next Process
print("\nNext Process:")
pq.display_next()

# Display All Processes
print("\nAll Pending Processes:")
pq.display_all()



# Count Processes
print("\nTotal Processes:")
pq.count()


