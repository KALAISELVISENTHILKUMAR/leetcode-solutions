class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        l=0
        zeros=0
        m=0
        for r in range(len(nums)):
            if nums[r]==0:
                zeros+=1
            while zeros>1:
                if nums[l]==0:
                    zeros-=1
                l+=1
            m=max(m,r-l+1)
        return m-1