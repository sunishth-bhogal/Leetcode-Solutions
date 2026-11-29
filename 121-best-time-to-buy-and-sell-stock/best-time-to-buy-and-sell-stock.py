class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        best = 0 
        lowestbuy = prices[0]

        for price in prices:
            if price < lowestbuy:
                lowestbuy = price
            best = max(best, (price - lowestbuy))
        
        return best


        