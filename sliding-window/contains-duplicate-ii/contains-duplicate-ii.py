# Contains Duplicate II (Sliding window, Easy)
# https://firecode.io/problems/py/contains-duplicate-ii?ref=gh

from typing import List

class Solution:
    def contains_nearby_duplicate(self, nums: List[int], k: int) -> bool:
        if not nums:
            return False

        i = 0
        j = 1

        while i < j and j < len(nums):
            if j - i > k:
                i += 1
            elif nums[i] == nums[j]:
                return True
            else:
                j += 1    

        return False
