class Solution(object):
    def shortestToChar(self, s, c):
        """
        :type s: str
        :type c: str
        :rtype: List[int]
        """
        pos = []

        for i in range(len(s)):
            if s[i] == c:
                pos.append(i)

        ans = []

        for i in range(len(s)):
            d = float('inf')

            for p in pos:
                d = min(d, abs(i - p))

            ans.append(d)

        return ans
            
        