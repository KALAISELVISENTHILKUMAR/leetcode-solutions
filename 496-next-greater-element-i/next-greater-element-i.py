class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        freq={}
        for x in nums2:
            while stack and x>stack[-1]:
                k=stack.pop()
                freq[k]=x
            stack.append(x)
        res=[]
        for x in nums1:
            res.append(freq.get(x,-1))
        return res