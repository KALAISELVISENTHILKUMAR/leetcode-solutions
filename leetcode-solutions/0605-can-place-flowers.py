class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        if n==0:
            return True
        k=len(flowerbed)
        for i in range(k):
            left=(i==0 or flowerbed[i-1]==0)
            right=(i==k-1 or flowerbed[i+1]==0)
            if flowerbed[i]==0 and left and right:
                flowerbed[i]=1
                n-=1
        return n<=0
