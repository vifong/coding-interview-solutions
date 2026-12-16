# Averages of Subarrays of Size K (Sliding window, Easy)
# https://firecode.io/problems/py/averages-of-subarrays-of-size-k?ref=gh

from typing import List, Mapping

class Solution:
    def averages(self, arr: List[int], k: int) -> List[float]:

        def avg(window_sum):
            return window_sum / k

        window_sum = 0
        for i in range(k):
            window_sum += arr[i]
        
        averages = [avg(window_sum)]

        window_start = 0
        for window_end in range(k, len(arr)):
            window_sum -= arr[window_start]
            window_sum += arr[window_end]
            averages.append(avg(window_sum))
            window_start += 1

        return averages
