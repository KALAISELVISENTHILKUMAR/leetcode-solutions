class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        p=0
        for x in nums:
            if x!=0:
                nums[p]=x
                p+=1
        while p<len(nums):
            nums[p]=0
            p+=1