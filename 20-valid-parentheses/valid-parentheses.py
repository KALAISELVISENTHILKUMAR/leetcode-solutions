class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for x in s:
            if x in '{[(':
                stack.append(x)
            else:
                if not stack:
                    return False
                else:
                    top=stack[-1]
                    if (x==')' and top!='(') or (x=='}' and top!='{') or (x==']' and top!='['):
                        return False
                    stack.pop()
        return len(stack)==0