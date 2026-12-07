class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen=set()
        while n!=1 and n not in seen:
            seen.add(n)
            sum=0
            while n:
               d=n%10
               sum+=(d*d)
               n=n//10
            n=sum
        return n==1

        
        
        