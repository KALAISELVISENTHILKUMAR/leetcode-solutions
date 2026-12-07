class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        freq={}
        for x in s:
            freq[x]=freq.get(x,0)+1
        for x in t:
            if x not in freq or freq[x]==0:
                return False
            freq[x]-=1
        return True
        