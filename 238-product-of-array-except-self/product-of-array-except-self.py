class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        ans=[1]*n
        l=1
        for i in range(n):
            ans[i]=l
            l=l*nums[i]
        r=1
        for i in range(n-1,-1,-1):
            ans[i]=ans[i]*r
            r=r*nums[i]
        return ans