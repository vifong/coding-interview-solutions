# Meeting Rooms (Sorting, Easy)
# https://firecode.io/problems/py/meeting-rooms?ref=gh

from typing import List

class Solution:
    def can_attend_meetings(self, intervals: List[List[int]]) -> bool:
        # sort by ascending start time
        # if interval[i]'s end time is greater than interval[i + 1]'s start time, then it's False

        intervals.sort(key=lambda interval: interval[0])

        for i in range(len(intervals) - 1):
            if intervals[i][1] > intervals[i + 1][0]:
                return False

        return True
