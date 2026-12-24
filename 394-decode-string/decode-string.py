class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        res=""
        num=0
        for x in s:
            if x.isdigit():
                num=num*10+int(x)
            elif 'a'<=x<='z':
                res+=x
            elif x=='[':
                stack.append((res,num))
                res=""
                num=0
            elif x==']':
                a=stack.pop()
                res=a[0]+res*a[1]  
        return res