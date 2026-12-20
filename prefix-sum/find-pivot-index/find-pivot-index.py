# Find Pivot Index (Prefix sum, Easy)
# https://firecode.io/problems/py/find-pivot-index?ref=gh

from typing import List

class Solution:
    def pivot_index(self, nums: List[int]) -> int:
        if not nums:
            return -1

        if len(nums) == 1:
            return 0

        left_sum = 0
        right_sum = sum(nums) - nums[0]

        for i in range(len(nums) - 1):
            if left_sum == right_sum:
                return i
            left_sum += nums[i]
            right_sum -= nums[i + 1] 
        
        return -1
