class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack=[]
        dict={
            ')':'(',
            '}':'{',
            ']':'['
        }
        for ch in s:
            if ch in'({[':
                stack.append(ch)
            else:
                if not stack or stack.pop()!=dict[ch]:
                    return False 
        return len(stack)==0

        