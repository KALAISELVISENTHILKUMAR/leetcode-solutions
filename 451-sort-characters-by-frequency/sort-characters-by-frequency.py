class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        freq={}
        for x in s:
            freq[x]=freq.get(x,0)+1
        res=sorted(freq.items(),key=lambda x:x[1],reverse=True)
        parts=[]
        for x,c in res:
            parts.append(x*c)
        return ''.join(parts)