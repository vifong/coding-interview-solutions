# Two Sum (Array, Easy)
# https://firecode.io/problems/py/two-sum?ref=gh

from typing import List

class Solution:
    def two_sum(self, arr: List[int], target: int) -> List[int]:
        prev_nums = {}
        for i, num in enumerate(arr):
            complement = target - num
            if complement in prev_nums:
                return [prev_nums[complement], i]
            prev_nums[num] = i
        return []
