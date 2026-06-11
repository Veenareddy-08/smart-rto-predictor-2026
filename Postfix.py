def proces(n1, n2, ch):
    if ch == "+":
        return n1 + n2
    elif ch == "-":
        return n1-n2
    elif ch == "*":
        return n1*n2
    elif ch == "/":
        return n1/n2
s=input()
stack = []
for ch in s:
    if ch.isdigit():
        stack.append(ch)
    else:
        n1 = stack.pop
        n2 = stack.pop()
        res = proces(n1, n2, ch)
        stack.append(res)
print(stack.pop())
