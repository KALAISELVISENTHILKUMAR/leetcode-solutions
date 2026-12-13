class Solution(object):
    def repeatedCharacter(self, s):
        """
        :type s: str
        :rtype: str
        """
        seen=set()
        for x in s:
            if x not in seen:
                seen.add(x)
            else:
                return x