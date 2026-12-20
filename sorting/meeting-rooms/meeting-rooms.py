# Meeting Rooms (Sorting, Easy)
# https://firecode.io/problems/py/meeting-rooms?ref=gh

from typing import List

class Solution:
    def can_attend_meetings(self, intervals: List[List[int]]) -> bool:
        if len(intervals) <= 1:
            return True
        
        # sort by ascending start time
        intervals.sort(key=lambda interval : interval[0])

        for i in range(1, len(intervals)):
            # conflict: if this interval's start time < last interval's end time
            if intervals[i][0] < intervals[i-1][1]:
                return False

        return True
