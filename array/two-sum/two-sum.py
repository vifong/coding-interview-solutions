# Two Sum (Array, Easy)
# https://firecode.io/problems/py/two-sum?ref=gh

from typing import List

class Solution:
    def two_sum(self, arr: List[int], target: int) -> List[int]:
        prev_numbers = {}
        for i, num in enumerate(arr):
            complement = target - num
            if complement in prev_numbers:
                return [prev_numbers[complement], i]
            prev_numbers[num] = i
        return []
