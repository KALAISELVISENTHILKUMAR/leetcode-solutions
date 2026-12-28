class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq={}
        for x in magazine:
            freq[x]=freq.get(x,0)+1
        for x in ransomNote:
            if freq.get(x,0)==0:
                return False
            else:
                freq[x]-=1
        return True

        