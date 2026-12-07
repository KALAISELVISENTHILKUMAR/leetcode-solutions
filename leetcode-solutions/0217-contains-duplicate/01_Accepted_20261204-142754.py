class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        seen=set()
        for c in nums:
            if c in seen:
                return True
            seen.add(c)
        return False