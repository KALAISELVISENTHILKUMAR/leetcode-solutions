class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        freq={}
        for x in arr:
            freq[x]=freq.get(x,0)+1
        l=list(freq.values())
        return len(l)==len(set(l))