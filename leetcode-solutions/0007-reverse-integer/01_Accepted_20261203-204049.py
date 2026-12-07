class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        maxx=2**31-1
        sign=-1 if x<0 else 1
        rev=0
        x=abs(x)
        while x!=0:
            d=x%10
            x=x//10
            if rev > (maxx-d)//10:
                return 0
            rev=rev*10+d
        return rev*sign
        