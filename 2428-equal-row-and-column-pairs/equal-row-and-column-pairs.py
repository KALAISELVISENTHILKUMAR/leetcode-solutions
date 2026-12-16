class Solution(object):
    def equalPairs(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n=len(grid)
        freq={}
        for row in range(n):
            x=tuple(grid[row])
            freq[x]=freq.get(x,0)+1
        c=0
        for col in range(n):
            x=tuple(grid[row][col] for row in range(n))
            if x in freq:
                c=c+freq[x]
        return c