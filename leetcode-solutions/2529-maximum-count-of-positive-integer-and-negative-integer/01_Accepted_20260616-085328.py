class Solution(object):
    def maximumCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=p=0
        for i in nums:
            if i<0:
                n+=1
            if i>0:
                p+=1
        return n if n>p else p
        