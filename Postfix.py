def postfix(exp):
    stack=[]
    for char in exp:
        if char.isdigit():
            stack.append(char)
        else:
            right=stack.pop()
            left=stack.pop()
            if char=='+':
                stack.append(left+right)
            elif char=='-':
                stack.append(left-right)
            elif char=='*':
                stack.append(left*right)
            else:
                stack.append(left/right)
    return stack[0]
print(postfix("5 2 + 3 *"))