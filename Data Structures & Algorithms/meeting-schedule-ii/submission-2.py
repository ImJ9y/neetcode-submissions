"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # 0   5   15
        # 10 20   40
        # 0                       /40
        #     5         15
        #         /10      /20

        startList = sorted(interval.start for interval in intervals)
        endList = sorted(interval.end for interval in intervals)

        end_idx = 0
        rooms = 0
        for start in startList:
            if start < endList[end_idx]:
                rooms += 1
            else:
                end_idx += 1
        
        return rooms