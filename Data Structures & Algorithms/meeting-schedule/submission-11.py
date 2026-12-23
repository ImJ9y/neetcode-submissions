"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        res = []

        intervals.sort(key = lambda i:i.start)

        for i in intervals:
            if res and res[-1][1] > i.start:
                res[-1][1] = max(res[-1][1], i.end)
            else:
                res.append([i.start, i.end])
            
        print(res)

        return True if len(res) == len(intervals) else False
