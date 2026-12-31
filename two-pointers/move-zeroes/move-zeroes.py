# Move Zeroes (Two pointers, Easy)
# https://firecode.io/problems/py/move-zeroes?ref=gh

from typing import List

class Solution:
    def move_zeroes(self, nums: List[int]) -> List[int]:
        if len(nums) < 2:
            return nums

        for i in range(len(nums)):
            # keep moving if not zero
            if nums[i] != 0:
                continue

            # if zero, we start our non-zero search from i            
            nextNonZero = i
            while nextNonZero < len(nums) and nums[nextNonZero] == 0:
                nextNonZero += 1

            if nextNonZero < len(nums):
                nums[i] = nums[nextNonZero]
                nums[nextNonZero] = 0
        
        return nums
