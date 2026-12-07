class Solution(object):
    def shuffle(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        k=[]
        for i in range(n):
            k.append(nums[i])
            k.append(nums[i+n])
        return k