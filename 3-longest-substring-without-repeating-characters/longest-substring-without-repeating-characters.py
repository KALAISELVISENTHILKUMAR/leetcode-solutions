class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        ls={}
        l=0
        mx=0

        for r, c in enumerate(s):
            l=max(l, ls.get(c, -1) + 1)
            ls[c]=r
            mx=max(mx, r - l + 1)

        return mx