class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        b=[]
        for c in nums:
            b.append(c*c)
        return sorted(b)
      
        