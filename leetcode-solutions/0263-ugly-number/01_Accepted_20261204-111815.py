class Solution(object):
    def isUgly(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n<=0:
            return False
        l=[2,3,5]
        for c in l:
            while n%c==0:
                n=n//c
        return n==1