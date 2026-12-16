class Solution(object):
    def closeStrings(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """
        if len(word1)!=len(word2) or set(word1)!=set(word2):
            return False
        freq1={}
        for i in range(len(word1)):
            x=word1[i]
            freq1[x]=freq1.get(x,0)+1
        freq2={}
        for i in range(len(word2)):
            x=word2[i]
            freq2[x]=freq2.get(x,0)+1

        if sorted(freq1.values())==sorted(freq2.values()):
            return True
        return False