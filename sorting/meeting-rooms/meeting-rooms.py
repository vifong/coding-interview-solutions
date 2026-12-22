# Meeting Rooms (Sorting, Easy)
# https://firecode.io/problems/py/meeting-rooms?ref=gh

from typing import List

class Solution:
    def can_attend_meetings(self, intervals: List[List[int]]) -> bool:
        # sort by ascending start time
        # if interval[i]'s end time is greater than interval[i + 1]'s start time, then it's False

        sorted_intervals = sorted(intervals, key=lambda interval: interval[0])

        for i in range(len(sorted_intervals) - 1):
            if sorted_intervals[i][1] > sorted_intervals[i + 1][0]:
                return False

        return True
