def balansed(s):
    for ch in s:
        stack = []
        if ch == "(" or ch == "[" or ch == "{":
            stack.append(ch)
        else:
            if stack[-1] == ch:
                stack.pop(ch)
            else:
                return False
    return True
s = input()
if balansed(s):
    print("balanced")
else:
    print("not balanced")