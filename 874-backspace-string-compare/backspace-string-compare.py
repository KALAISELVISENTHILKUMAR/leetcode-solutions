class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s1=[]
        s2=[]
        for x in s:
            if x!='#':
                s1.append(x)
            elif s1:
                s1.pop()
        for x in t:
            if x!='#':
                s2.append(x)
            elif s2:
                s2.pop()
        return s1==s2