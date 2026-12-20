# Contains Duplicate II (Sliding window, Easy)
# https://firecode.io/problems/py/contains-duplicate-ii?ref=gh

from typing import List
from collections import defaultdict

class Solution:
    def contains_nearby_duplicate(self, nums: List[int], k: int) -> bool:
        # sliding window, keep track of a value counter map
        window_counts = defaultdict(int)
        window_start = 0
        for window_end in range(len(nums)):
            window_counts[nums[window_end]] += 1
            if window_counts[nums[window_end]] > 1:
                return True

            # reached max window size -> shift to the right
            if window_end - window_start == k:
                window_counts[nums[window_start]] -= 1
                window_start += 1

        return False
