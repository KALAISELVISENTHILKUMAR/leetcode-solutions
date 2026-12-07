class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        s=0
        k=[]
        for x in nums:
            s=x+s
            k.append(s)
        return k


        