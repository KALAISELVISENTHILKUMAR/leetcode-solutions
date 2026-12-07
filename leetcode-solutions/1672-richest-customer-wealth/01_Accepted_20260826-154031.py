class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        k=[]
        for i in accounts:
            k.append(sum(i))
        return max(k)