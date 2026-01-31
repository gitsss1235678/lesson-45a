class GFG:
    # Node of a doubly linked list
    class Node:
        data = 0
        prev = None
        next = None
    
    # Function to get a new node
    @staticmethod
    def getnode(data):
        newNode = GFG.Node()
        newNode.data = data
        newNode.prev = None
        newNode.next = None
        return newNode
    
    # A structure to represent a deque
    class Deque:
        front = None
        rear = None
        Size = 0

    def __init__(self):
        self.front = None
        self.rear = None
        self.Size = 0

    # Function to check whether deque is empty or not
    def isEmpty(self):
        return (self.front == None)
    
    # Function to return the number of elements in the deque
    def size(self):
        return self.Size
    
    # Function to insert an element at the front end
    def insertFront(self, data):
        newNode = GFG.Node.getnode(data)

        if (newNode == None):
            print("Overflow\n", ends="")
        else:
            newNode.next = self.front
            self.front.prev = newNode
            self.front = newNode

        # Increments count of elements by 1
        self.Size += 1

    # Function to insert an element at the rear end
    def insertRear(self,data):
        newNode = GFG.Node.getnode(data)