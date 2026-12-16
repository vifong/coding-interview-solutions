# Maximum Sum Subarray of Size K (Sliding window, Easy)
# https://firecode.io/problems/py/maximum-sum-subarray-of-size-k?ref=gh

from typing import List

class Solution:
    def max_sum(self, arr: List[int], k: int) -> int:

        window_sum = 0
        for i in range(0, k):
            window_sum += arr[i]
        largest_sum = window_sum

        for i in range(len(arr) - k):
            window_sum = window_sum - arr[i] + arr[i+k]
            if window_sum > largest_sum:
                largest_sum = window_sum
        
        return largest_sum
