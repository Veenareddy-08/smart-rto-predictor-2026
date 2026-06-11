class stack:
    def __init__(self, arr, size):
        self.a = arr
        self.n = size
    def push(self, a):
        if len(self.a) == n:
            print("overflow")
            return
        self.a.append(a)
    def pop(self):
        if len(self.a) == 0:
            print("underflow")
            return
        print(self.a[-1])
        self.a.pop()
    def show(self):
        if len(self.a) == 0:
            print("empty")
            return
        for i in range(len(self.a)-1, -1, -1):
            print(self.a[i], end=" ")
        print()
n = int(input())
a = list(map(int, input().split()))
ob = stack(a, n)
ob.push(6)
ob.push(7)
ob.push(8)
ob.show()
ob.pop()
ob.show()