def balanced(s):
    stack = []

    for ch in s:
        if ch in "([{":
            stack.append(ch)

        elif ch in ")]}":
            if not stack:
                return False

            r = stack.pop()

            if ch == ")" and r != "(":
                return False
            elif ch == "]" and r != "[":
                return False
            elif ch == "}" and r != "{":
                return False

    return len(stack) == 0


s = input()

if balanced(s):
    print("balanced")
else:
    print("not balanced")