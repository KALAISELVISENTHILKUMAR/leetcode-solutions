class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=''.join(x for x in s if x.isalnum())
        l=0
        r=len(s)-1
        while l<r:
            if s[l].lower()!=s[r].lower():
                return False
            l+=1
            r-=1
        return True