class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        tot=sum(nums)
        left=0
        for i in range(len(nums)):
            right=tot-left-nums[i]
            if left==right:
                return i
            else:
                left+=nums[i]
        return -1