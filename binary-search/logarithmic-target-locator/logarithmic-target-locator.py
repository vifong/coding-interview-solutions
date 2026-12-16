# Binary Search (Binary search, Easy)
# https://firecode.io/problems/py/logarithmic-target-locator?ref=gh

from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # return self._recursive_search(nums, 0, len(nums) - 1, target)
        return self._iterative_search(nums, target)

    def _iterative_search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = (start + end) // 2
            # search left side
            if nums[mid] > target:
                end = mid - 1
            # search right side
            elif nums[mid] < target:
                start = mid + 1
            # match
            else:
                return mid

        return -1

    def _recursive_search(self, nums: List[int], start: int, end: int, target: int) -> int:
        if start > end:
            return -1

        mid = (start + end) // 2
        # search left side
        if nums[mid] > target:
            return self._recursive_search(nums, start, mid - 1, target)
        # search right side
        elif nums[mid] < target:
            return self._recursive_search(nums, mid + 1, end, target)
        # match
        else:
            return mid
