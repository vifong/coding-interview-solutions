# Averages of Subarrays of Size K (Sliding window, Easy)
# https://firecode.io/problems/py/averages-of-subarrays-of-size-k?ref=gh

from typing import List, Mapping

class Solution:
    def averages(self, arr: List[int], k: int) -> List[float]:

        averages = []
        window_sum = 0
        window_start = 0

        for window_end in range(len(arr)):
            window_sum += arr[window_end]

            if (window_end - window_start + 1) == k:
                avg = window_sum / k
                averages.append(avg)
                window_sum -= arr[window_start]
                window_start += 1

        return averages
