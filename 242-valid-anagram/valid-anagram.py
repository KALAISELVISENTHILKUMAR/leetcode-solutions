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
            freq[x]=freq.get(x,0)-1
        return all(v==0 for v in freq.values())
        