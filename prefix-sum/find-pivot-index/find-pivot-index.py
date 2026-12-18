# Find Pivot Index (Prefix sum, Easy)
# https://firecode.io/problems/py/find-pivot-index?ref=gh

from typing import List

class Solution:
    def pivot_index(self, nums: List[int]) -> int:
        left_sum = 0
        right_sum = sum(nums)

        for i in range(len(nums)):
            right_sum -= nums[i]
            if left_sum == right_sum:
                return i
            left_sum += nums[i]

        return -1
