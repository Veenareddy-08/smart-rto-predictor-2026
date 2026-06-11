class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
class Stack:
    def __init__(self):
        self.top = None
    def push(self, x):
        n=Node(x)
        if self.top == None:
            self.top = n
        else:
            n.next = self.top
            self.top = n
    def pop(self):
        if self.top == None:
            print("stsck is underflow")
            return
        print(self.top.data)
        self.top = self.top.next
    print()
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()     # 30 20 10

s.peek()        # 30

s.pop()         # removes 30

s.display()     # 20 10

s.pop()         # removes 20
s.pop()         # removes 10
s.pop()         # Underflow