# Best Time to Buy and Sell Stock (Array, Easy)
# https://firecode.io/problems/py/best-time-to-buy-and-sell-stock?ref=gh

from typing import List

class Solution:
    def max_profit(self, prices: List[int]) -> int:
        curr_lowest_price_ndx = 0
        curr_highest_price_ndx = 0
        max_profit = 0

        for i, p in enumerate(prices):
            if p < prices[curr_lowest_price_ndx]:
                curr_lowest_price_ndx = i

            if curr_lowest_price_ndx >= curr_highest_price_ndx or p >= prices[curr_highest_price_ndx]:
                curr_highest_price_ndx = i

            if curr_highest_price_ndx > curr_lowest_price_ndx: 
                curr_profit = prices[curr_highest_price_ndx] - prices[curr_lowest_price_ndx]
                max_profit = max(max_profit, curr_profit)

        return max_profit
