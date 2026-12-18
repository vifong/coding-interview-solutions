# Best Time to Buy and Sell Stock (Array, Easy)
# https://firecode.io/problems/py/best-time-to-buy-and-sell-stock?ref=gh

from typing import List

class Solution:
    def max_profit(self, prices: List[int]) -> int:

        curr_min = prices[0]
        max_profit = 0
        for i in range(1, len(prices)):
            if prices[i] - curr_min > max_profit:
                max_profit = prices[i] - curr_min
            if prices[i] < curr_min:
                curr_min = prices[i]
        return max_profit
