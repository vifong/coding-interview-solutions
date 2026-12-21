# Move Zeroes (Two pointers, Easy)
# https://firecode.io/problems/py/move-zeroes?ref=gh

from typing import List

class Solution:
    def move_zeroes(self, nums: List[int]) -> List[int]:
        nextNonZero = 0
        i = 0
        while i < len(nums) and nextNonZero < len(nums):
            while nextNonZero < len(nums) - 1 and nums[nextNonZero] == 0:
                nextNonZero += 1
            if nums[i] == 0:
                nums[i] = nums[nextNonZero]
                nums[nextNonZero] = 0
            i += 1
            nextNonZero += 1

        return nums
