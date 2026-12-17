# Move Zeroes (Two pointers, Easy)
# https://firecode.io/problems/py/move-zeroes?ref=gh

from typing import List

class Solution:
    def move_zeroes(self, nums: List[int]) -> List[int]:
        # arr of size 1 -> return as-is
        if len(nums) < 2:
            return nums

        j = 0
        for i in range(len(nums) - 1):
            if nums[i] != 0:
                continue
            
            if j == 0:
                j = i + 1
            while j < len(nums) and nums[j] == 0:
                j += 1
            if j < len(nums) and nums[j] != 0:
                nums[i] = nums[j]
                nums[j] = 0

        return nums
