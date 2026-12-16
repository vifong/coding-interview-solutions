# Binary Search (Binary search, Easy)
# https://firecode.io/problems/py/logarithmic-target-locator?ref=gh

from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self._search(nums, 0, len(nums) - 1, target)

    def _search(self, nums: List[int], start: int, end: int, target: int):
        if start > end:
            return -1

        mid = (start + end) // 2
        # search left side
        if nums[mid] > target:
            return self._search(nums, start, mid - 1, target)
        # search right side
        elif nums[mid] < target:
            return self._search(nums, mid + 1, end, target)
        # match
        else:
            return mid
