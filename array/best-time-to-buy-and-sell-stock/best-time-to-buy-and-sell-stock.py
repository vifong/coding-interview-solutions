# Best Time to Buy and Sell Stock (Array, Easy)
# https://firecode.io/problems/py/best-time-to-buy-and-sell-stock?ref=gh

from typing import List

class Solution:
    def max_profit(self, prices: List[int]) -> int:

        min_price_ndx = 0
        curr_max_profit = 0

        for i in range(1, len(prices)):
            curr_max_profit = max(curr_max_profit, prices[i] - prices[min_price_ndx])
            if prices[i] < prices[min_price_ndx]:
                min_price_ndx = i

        return curr_max_profit
