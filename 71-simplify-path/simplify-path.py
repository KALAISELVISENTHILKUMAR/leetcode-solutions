class Solution:
    def simplifyPath(self, path: str) -> str:
        parts=path.split('/')
        stack=[]
        for x in parts:
            if stack and x=='..':
                stack.pop()
            elif x not in ['.','','..']:
                stack.append(x)
        return '/'+'/'.join(stack)
