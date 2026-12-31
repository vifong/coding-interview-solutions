# Move Zeroes (Two pointers, Easy)
# https://firecode.io/problems/py/move-zeroes?ref=gh

from typing import List

class Solution:
    def move_zeroes(self, nums: List[int]) -> List[int]:
        if len(nums) < 2:
            return nums

        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write], nums[read] = nums[read], nums[write]
                write += 1

        return nums
