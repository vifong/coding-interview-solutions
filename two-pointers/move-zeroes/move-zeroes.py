# Move Zeroes (Two pointers, Easy)
# https://firecode.io/problems/py/move-zeroes?ref=gh

from typing import List

class Solution:
    def move_zeroes(self, nums: List[int]) -> List[int]:
        # arr of size 1 -> return as-is
        if len(nums) < 2:
            return nums

        nextNonZero = None
        for i in range(len(nums) - 1):
            if nums[i] != 0:
                continue
            
            if not nextNonZero:
                nextNonZero = i + 1
            while nextNonZero < len(nums) and nums[nextNonZero] == 0:
                nextNonZero += 1
            if nextNonZero < len(nums) and nums[nextNonZero] != 0:
                nums[i] = nums[nextNonZero]
                nums[nextNonZero] = 0

        return nums
