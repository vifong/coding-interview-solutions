# Find Pivot Index (Prefix sum, Easy)
# https://firecode.io/problems/py/find-pivot-index?ref=gh

from typing import List

class Solution:
    def pivot_index(self, nums: List[int]) -> int:
        left_sum = 0
        right_sum = sum(nums)

        for i in range(len(nums)):
            if i > 0:
                left_sum += nums[i-1]
            if i < len(nums):
                right_sum -= nums[i]
            if left_sum == right_sum:
                return i

        return -1
