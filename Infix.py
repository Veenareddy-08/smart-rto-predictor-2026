def prev(i):
    if i == "*/":
        return 2
    elif i in "+-":
        return 1
    else:
        return 0

s = input()
p = ""
op = []
for i in s:
    if i.isalnum():
        p = p+i
    elif i == "(":
        op.append(i)
    elif i == ")":
        while op and op[-1] != "(":
            p = p + op.pop()
        op.pop()
    else:
        if len(op) == 0:
            op.append(i)
        else:
            while op and prev(i) <= prev(op[-1]):
                p = p + op.pop()
            op.append(i)
while op:
    p = p + op.pop()
print(p)