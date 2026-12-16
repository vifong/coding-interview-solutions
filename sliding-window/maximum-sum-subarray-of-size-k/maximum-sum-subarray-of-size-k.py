# Maximum Sum Subarray of Size K (Sliding window, Easy)
# https://firecode.io/problems/py/maximum-sum-subarray-of-size-k?ref=gh

from typing import List

class Solution:
    def max_sum(self, arr: List[int], k: int) -> int:
        # Initial window sum
        window_sum = 0
        for i in range(k):
            window_sum += arr[i]

        max_sum = window_sum

        left = 0
        for right in range(k, len(arr)):
            window_sum -= arr[left]
            window_sum += arr[right]
            left += 1
            # Keep track of max
            if window_sum > max_sum:
                max_sum = window_sum
        
        return max_sum
