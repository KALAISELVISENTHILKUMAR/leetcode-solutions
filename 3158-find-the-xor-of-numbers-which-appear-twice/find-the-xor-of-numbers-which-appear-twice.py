class Solution(object):
    def duplicateNumbersXOR(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s=set()
        ans=0
        for x in nums:
            if x not in s:
                s.add(x)
            else:
                ans=ans^x
        return ans