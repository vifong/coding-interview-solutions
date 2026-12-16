# Averages of Subarrays of Size K (Sliding window, Easy)
# https://firecode.io/problems/py/averages-of-subarrays-of-size-k?ref=gh

from typing import List

class Solution:
    def averages(self, arr: List[int], k: int) -> List[float]:

        def avg(window_sum):
            return window_sum / k

        avgs = []
        window_sum = 0.0
        start = 0
        for end in range(len(arr)):
            window_sum += arr[end]
            # Reached the end of the window -> compute avg and slide window
            if end - start + 1 == k:
                avgs.append(avg(window_sum))
                window_sum -= arr[start]
                start += 1
        return avgs
