# Maximum Sum Subarray of Size K (Sliding window, Easy)
# https://firecode.io/problems/py/maximum-sum-subarray-of-size-k?ref=gh

from typing import List

class Solution:
    def max_sum(self, arr: List[int], k: int) -> int:
        largest_sum = float('-inf')

        window_sum = 0
        window_start = 0
        for window_end in range(len(arr)):
            window_sum += arr[window_end]

            # max window size
            if window_end - window_start + 1 == k:
                largest_sum = max(largest_sum, window_sum)
                window_sum -= arr[window_start]
                window_start += 1

        return largest_sum
