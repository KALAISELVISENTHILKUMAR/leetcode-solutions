class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        a,b=set(nums1),set(nums2)
        return [list(a-b),list(b-a)]