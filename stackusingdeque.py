from collections import dequeue
s = dequeue()
while True:
    print("1.push\n2.pop\n3.print\n4.Exit")
    ch = int(input())
    if ch == 1:
        x = int(input())
        s.append(x)
    elif ch == 2:
        if s:
            print(s.pop())
        else:
            print("underflow")
    elif ch == 3:
        r = s.copy()
        r.reverse
        print(*r)
    elif ch == 4:
        break
    else:
        print("invalid")
        
        