# Best Time to Buy and Sell Stock (Array, Easy)
# https://firecode.io/problems/py/best-time-to-buy-and-sell-stock?ref=gh

from typing import List

class Solution:
    def max_profit(self, prices: List[int]) -> int:
        lowest_day = 0
        max_profits = 0

        for i in range(1, len(prices)):
            potential_profit = prices[i] - prices[lowest_day]
            max_profits = max(max_profits, potential_profit)
            
            if prices[i] < prices[lowest_day]:
                lowest_day = i

        return max_profits
