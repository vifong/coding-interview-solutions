# Contains Duplicate II (Sliding window, Easy)
# https://firecode.io/problems/py/contains-duplicate-ii?ref=gh

from typing import List
from collections import defaultdict

class Solution:
    def contains_nearby_duplicate(self, nums: List[int], k: int) -> bool:
        counts = defaultdict(int)

        window_start = 0
        for window_end, end_num in enumerate(nums):
            counts[end_num] += 1
            if counts[end_num] > 1:
                return True

            if window_end - window_start == k:
                start_num = nums[window_start]
                counts[start_num] -= 1
                window_start += 1

        return False
