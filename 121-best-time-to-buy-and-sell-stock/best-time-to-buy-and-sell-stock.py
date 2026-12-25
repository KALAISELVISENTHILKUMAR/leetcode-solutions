class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        price=prices[0]
        profit=0
        for x in prices[1:]:
            if x<price:
                price=x
            else:
                profit=max(x-price,profit)
        return profit
            
